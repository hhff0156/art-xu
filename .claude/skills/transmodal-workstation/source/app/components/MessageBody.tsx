"use client";
import { useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { MediaLightbox, MediaThumb, type MediaItem } from "./MediaLightbox";
import { useMediaStatus, getStatus, persistStatus } from "@/lib/mediaStore";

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

// Local-attachment extensions we can render in the browser by streaming the
// bytes through /api/vault-file. (obsidian:// URLs can't be loaded by <img>.)
const IMG_EXT = /\.(png|jpe?g|gif|webp|svg|avif|bmp|ico)$/i;
const VID_EXT = /\.(mp4|webm|mov|m4v)$/i;
const AUD_EXT = /\.(mp3|wav|ogg|m4a|aac|flac)$/i;

function preprocessWikilinks(md: string): string {
  // The leading `!` (bang) distinguishes an embed `![[x]]` from a link `[[x]]`.
  return md.replace(
    /(!?)\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,
    (_full, bang, target, label) => {
      const file = String(target).trim();
      const display = String(label ?? file.split("/").pop()).trim();

      // Embedded local media → serve through the app so the browser can fetch
      // the actual bytes (these become an image/video card downstream).
      if (bang === "!") {
        const url = `/api/vault-file?path=${encodeURIComponent(file)}`;
        if (IMG_EXT.test(file)) return `![${display}](${url})`;
        if (VID_EXT.test(file)) return `<video controls src="${url}" width="640"></video>`;
        if (AUD_EXT.test(file)) return `<audio controls src="${url}"></audio>`;
      }

      // Everything else (note embeds, plain wikilinks) → open-in-Obsidian link.
      const url = `obsidian://open?vault=${encodeURIComponent(
        VAULT_NAME,
      )}&file=${encodeURIComponent(file.replace(/\.md$/, ""))}`;
      return `[${display}](${url})`;
    },
  );
}

const MEDIA_RE =
  /(!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\))|(<video\b[^>]*>(?:[\s\S]*?<\/video>)?)|(<audio\b[^>]*>(?:[\s\S]*?<\/audio>)?)/g;

function attr(tag: string, name: string): string | undefined {
  const m = new RegExp(`\\b${name}\\s*=\\s*"([^"]*)"`, "i").exec(tag);
  return m?.[1];
}

// Spans covered by fenced code blocks (``` fences) or inline code (single
// backticks). Media syntax inside these must stay LITERAL — a snippet like
// "paste ![](url) to save" is documentation, not a second image to render.
function codeRegions(raw: string): Array<[number, number]> {
  const regions: Array<[number, number]> = [];
  const CODE_RE = /```[\s\S]*?```|~~~[\s\S]*?~~~|`[^`\n]+`/g;
  let c: RegExpExecArray | null;
  while ((c = CODE_RE.exec(raw)) !== null) {
    regions.push([c.index, c.index + c[0].length]);
  }
  return regions;
}

function parseSegments(raw: string): Segment[] {
  const regions = codeRegions(raw);
  const inCode = (i: number) => regions.some(([s, e]) => i >= s && i < e);
  const out: Segment[] = [];
  let lastIdx = 0;
  let m: RegExpExecArray | null;
  MEDIA_RE.lastIndex = 0;
  while ((m = MEDIA_RE.exec(raw)) !== null) {
    // Media inside a code span/fence is a literal snippet — skip it so it
    // renders as copyable text, not a duplicate thumbnail.
    if (inCode(m.index)) continue;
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
    } else if (m[5]) {
      // audio tag
      const src = attr(m[5], "src");
      if (src) {
        out.push({ kind: "media", item: { kind: "audio", url: src } });
      }
    }
    lastIdx = MEDIA_RE.lastIndex;
  }
  if (lastIdx < raw.length) {
    out.push({ kind: "text", text: raw.slice(lastIdx) });
  }
  return out;
}

/**
 * Fenced code block with a Claude-style one-click copy button pinned to the
 * top-right corner. Inline `code` (no <pre> wrapper) is untouched.
 *
 * The button reads the rendered text via a ref on the inner <pre>, so it copies
 * exactly what's shown (trailing newline trimmed). localhost is a secure context
 * so the async Clipboard API works; a textarea+execCommand fallback covers the
 * rest.
 */
function CodeBlock(props: React.ComponentPropsWithoutRef<"pre">) {
  const preRef = useRef<HTMLPreElement>(null);
  const [copied, setCopied] = useState(false);

  async function copy() {
    const text = (preRef.current?.textContent ?? "").replace(/\n$/, "");
    if (!text) return;
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand("copy");
      } catch {
        /* clipboard unavailable — silently no-op */
      }
      document.body.removeChild(ta);
    }
    setCopied(true);
    window.setTimeout(() => setCopied(false), 1500);
  }

  return (
    <div className="code-block">
      <button
        type="button"
        className={`code-copy-btn${copied ? " is-copied" : ""}`}
        onClick={copy}
        title={copied ? "已复制" : "复制代码"}
        aria-label={copied ? "已复制" : "复制代码"}
      >
        {copied ? (
          <>
            <svg
              width="13"
              height="13"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2.6"
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden="true"
            >
              <polyline points="20 6 9 17 4 12" />
            </svg>
            已复制
          </>
        ) : (
          <>
            <svg
              width="13"
              height="13"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden="true"
            >
              <rect x="9" y="9" width="13" height="13" rx="2" ry="2" />
              <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
            </svg>
            复制
          </>
        )}
      </button>
      <pre ref={preRef} {...props} />
    </div>
  );
}

export function MessageBody({ text }: { text: string }) {
  const [lightbox, setLightbox] = useState<MediaItem | null>(null);
  const processed = preprocessWikilinks(text);
  const segments = parseSegments(processed);

  // All image items in THIS message — used for "star one → draft the rest".
  const siblingImages: MediaItem[] = segments
    .filter((s): s is { kind: "media"; item: MediaItem } => s.kind === "media")
    .map((s) => s.item)
    .filter((it) => it.kind === "image");

  const toggleStar = (item: MediaItem) => {
    const nextStarred = getStatus(item.url) !== "star"; // toggle
    persistStatus(item, nextStarred);
    if (nextStarred && item.kind === "image") {
      // Auto-draft any sibling image not yet decided.
      for (const sib of siblingImages) {
        if (sib.url !== item.url && getStatus(sib.url) === undefined) {
          persistStatus(sib, false);
        }
      }
    }
  };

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
                              // /api/open-folder is POST-only now; pull the
                              // target path off the query string and send it
                              // as JSON body. Old hrefs of the form
                              // `/api/open-folder?path=<abs>` keep working.
                              const u = new URL(href, window.location.origin);
                              const p = u.searchParams.get("path") ?? "";
                              fetch("/api/open-folder", {
                                method: "POST",
                                headers: { "Content-Type": "application/json" },
                                body: JSON.stringify({ path: p }),
                              }).catch(() => {});
                            }}
                            style={{ cursor: "pointer" }}
                          >
                            {children}
                          </a>
                        );
                      }
                      if (href?.startsWith("obsidian://")) {
                        return (
                          <a
                            {...rest}
                            href={href}
                            onClick={(e) => {
                              e.preventDefault();
                              window.location.href = href;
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
                          target="_blank"
                          rel="noopener noreferrer"
                        >
                          {children}
                        </a>
                      );
                    },
                    // Fenced code blocks get a top-right copy button.
                    pre: ({ node: _node, ...preProps }) => (
                      <CodeBlock {...preProps} />
                    ),
                  }}
                >
                  {seg.text}
                </ReactMarkdown>
              </div>
            );
          }
          if (seg.item.kind === "audio") {
            // Audio has no thumbnail / lightbox — render an inline player.
            return (
              <audio
                key={i}
                controls
                src={seg.item.url}
                className="w-full"
                style={{ minWidth: "240px" }}
              />
            );
          }
          return (
            <ConnectedThumb
              key={i}
              item={seg.item}
              onOpen={() => setLightbox(seg.item)}
              onToggleStar={() => toggleStar(seg.item)}
            />
          );
        })}
      </div>
      {lightbox && (
        <ConnectedLightbox
          item={lightbox}
          onToggleStar={() => toggleStar(lightbox)}
          onClose={() => setLightbox(null)}
        />
      )}
    </>
  );
}

/** Subscribes to one url's star status so the card re-renders on toggle. */
function ConnectedThumb({
  item,
  onOpen,
  onToggleStar,
}: {
  item: MediaItem;
  onOpen: () => void;
  onToggleStar: () => void;
}) {
  const status = useMediaStatus(item.url);
  return (
    <MediaThumb
      item={item}
      onClick={onOpen}
      status={status}
      onToggleStar={onToggleStar}
    />
  );
}

function ConnectedLightbox({
  item,
  onToggleStar,
  onClose,
}: {
  item: MediaItem;
  onToggleStar: () => void;
  onClose: () => void;
}) {
  const status = useMediaStatus(item.url);
  return (
    <MediaLightbox
      item={item}
      status={status}
      onToggleStar={onToggleStar}
      onClose={onClose}
    />
  );
}
