"use client";
import { useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { MediaLightbox, MediaThumb, type MediaItem } from "./MediaLightbox";

/**
 * Renders an assistant text block with Markdown + Claudian-style media cards.
 *
 * The text is split into segments:
 *   - text  → ReactMarkdown (full width, headings, lists, tables, code, etc.)
 *   - image → MediaThumb (~48% width, click to open Lightbox)
 *   - video → MediaThumb (poster + ▶ overlay, click to play in Lightbox)
 *
 * Consecutive media segments naturally wrap 2 per row via flex-wrap.
 *
 * Recognized media syntaxes:
 *   ![alt](url)                                          → image
 *   <video ... src="url" ... [poster="url"] ... />       → video
 */

// Vault folder name for building obsidian:// URLs in wikilink rewrites.
// Override at build time via NEXT_PUBLIC_VAULT_NAME if your vault folder
// isn't called "Obsidian Vault".
const VAULT_NAME = process.env.NEXT_PUBLIC_VAULT_NAME ?? "Obsidian Vault";

type Segment =
  | { kind: "text"; text: string }
  | { kind: "media"; item: MediaItem };

function preprocessWikilinks(md: string): string {
  return md.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_full, target, label) => {
    const file = String(target).trim();
    const display = String(label ?? file.split("/").pop()).trim();
    const url = `obsidian://open?vault=${encodeURIComponent(
      VAULT_NAME,
    )}&file=${encodeURIComponent(file.replace(/\.md$/, ""))}`;
    return `[${display}](${url})`;
  });
}

const MEDIA_RE =
  /(!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\))|(<video\b[^>]*>(?:[\s\S]*?<\/video>)?)/g;

function attr(tag: string, name: string): string | undefined {
  const m = new RegExp(`\\b${name}\\s*=\\s*"([^"]*)"`, "i").exec(tag);
  return m?.[1];
}

function parseSegments(raw: string): Segment[] {
  const out: Segment[] = [];
  let lastIdx = 0;
  let m: RegExpExecArray | null;
  while ((m = MEDIA_RE.exec(raw)) !== null) {
    if (m.index > lastIdx) {
      out.push({ kind: "text", text: raw.slice(lastIdx, m.index) });
    }
    if (m[1]) {
      // markdown image
      out.push({
        kind: "media",
        item: { kind: "image", url: m[3], alt: m[2] || undefined },
      });
    } else if (m[4]) {
      // video tag
      const tag = m[4];
      const src = attr(tag, "src");
      if (src) {
        out.push({
          kind: "media",
          item: { kind: "video", url: src, poster: attr(tag, "poster") },
        });
      }
    }
    lastIdx = MEDIA_RE.lastIndex;
  }
  if (lastIdx < raw.length) {
    out.push({ kind: "text", text: raw.slice(lastIdx) });
  }
  return out;
}

export function MessageBody({ text }: { text: string }) {
  const [lightbox, setLightbox] = useState<MediaItem | null>(null);
  const processed = preprocessWikilinks(text);
  const segments = parseSegments(processed);

  return (
    <>
      <div className="flex flex-wrap gap-3 items-start">
        {segments.map((seg, i) => {
          if (seg.kind === "text") {
            if (!seg.text.trim()) return null;
            return (
              <div key={i} className="w-full md-body">
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  components={{
                    a: ({ href, children, ...rest }) => {
                      if (href?.startsWith("/api/open-folder")) {
                        return (
                          <a
                            {...rest}
                            href={href}
                            onClick={(e) => {
                              e.preventDefault();
                              fetch(href).catch(() => {});
                            }}
                            style={{ cursor: "pointer" }}
                          >
                            {children}
                          </a>
                        );
                      }
                      return (
                        <a
                          {...rest}
                          href={href}
                          target={href?.startsWith("obsidian://") ? "_self" : "_blank"}
                          rel="noopener noreferrer"
                        >
                          {children}
                        </a>
                      );
                    },
                  }}
                >
                  {seg.text}
                </ReactMarkdown>
              </div>
            );
          }
          return (
            <MediaThumb
              key={i}
              item={seg.item}
              onClick={() => setLightbox(seg.item)}
            />
          );
        })}
      </div>
      {lightbox && <MediaLightbox item={lightbox} onClose={() => setLightbox(null)} />}
    </>
  );
}
