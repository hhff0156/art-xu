import { NextRequest, NextResponse } from "next/server";
import { readdir, stat } from "node:fs/promises";
import { createReadStream } from "node:fs";
import { Readable } from "node:stream";
import { resolve, join, extname, sep } from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

/**
 * Serves a file from inside the Obsidian vault over HTTP so the browser can
 * render it (the chat panel rewrites `![[local.png]]` embeds to point here).
 *
 * Why this exists: an `<img src="obsidian://open?...">` can't be loaded by a
 * browser — `obsidian://` is a protocol that launches the Obsidian app, not an
 * HTTP resource. Local vault attachments therefore showed up blank. This route
 * streams the actual bytes from VAULT_ROOT with a correct Content-Type.
 *
 * Obsidian-aware resolution: wikilink embeds use the *shortest path that
 * uniquely identifies a file*, so an embed like `![[素材/logo-assets/x.png]]`
 * is NOT rooted at the vault root. We resolve it the way Obsidian does —
 * exact path first, then a path-suffix / basename match against a cached file
 * index of the vault.
 *
 * Security: every candidate is read from a walk that starts at VAULT_ROOT, and
 * a final containment check refuses anything resolving outside the vault.
 */

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

const MIME: Record<string, string> = {
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".gif": "image/gif",
  ".webp": "image/webp",
  ".svg": "image/svg+xml",
  ".avif": "image/avif",
  ".bmp": "image/bmp",
  ".ico": "image/x-icon",
  ".mp4": "video/mp4",
  ".webm": "video/webm",
  ".mov": "video/quicktime",
  ".m4v": "video/x-m4v",
  ".mp3": "audio/mpeg",
  ".wav": "audio/wav",
  ".ogg": "audio/ogg",
  ".m4a": "audio/mp4",
  ".aac": "audio/aac",
  ".flac": "audio/flac",
  ".pdf": "application/pdf",
};

// Skip heavy / irrelevant trees when indexing the vault.
const skipDir = (name: string) => name.startsWith(".") || name === "node_modules";

// Cached flat list of every file under the vault root (vault-relative paths
// are derived on demand). Rebuilt at most once per TTL.
let fileCache: { at: number; files: string[] } | null = null;
const TTL_MS = 60_000;

async function listVaultFiles(root: string): Promise<string[]> {
  const out: string[] = [];
  async function walk(dir: string) {
    let entries;
    try {
      entries = await readdir(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const e of entries) {
      if (e.isDirectory()) {
        if (!skipDir(e.name)) await walk(join(dir, e.name));
      } else if (e.isFile()) {
        out.push(join(dir, e.name));
      }
    }
  }
  await walk(root);
  return out;
}

async function vaultIndex(root: string): Promise<string[]> {
  const now = Date.now();
  if (fileCache && now - fileCache.at < TTL_MS) return fileCache.files;
  const files = await listVaultFiles(root);
  fileCache = { at: now, files };
  return files;
}

const toPosix = (p: string) => p.split(sep).join("/");

type ResolveResult =
  | { kind: "ok"; abs: string }
  | { kind: "ambiguous"; candidates: string[] }
  | { kind: "not-found" };

async function resolveVaultPath(
  root: string,
  target: string,
): Promise<ResolveResult> {
  const clean = toPosix(target).replace(/^\/+/, "");

  // 1) Exact path under the vault root (covers fully-rooted links).
  const direct = resolve(root, clean);
  if (direct === root || direct.startsWith(root + sep)) {
    try {
      if ((await stat(direct)).isFile()) return { kind: "ok", abs: direct };
    } catch {
      /* not a direct hit — fall through to index lookup */
    }
  }

  // 2) Obsidian-style suffix / basename match.
  const files = await vaultIndex(root);
  const targetLc = clean.toLowerCase();
  const baseLc = clean.split("/").pop()!.toLowerCase();
  const suffixHits: string[] = [];
  const baseHits: string[] = [];
  for (const abs of files) {
    const relLc = toPosix(abs.slice(root.length + 1)).toLowerCase();
    if (relLc === targetLc || relLc.endsWith("/" + targetLc)) suffixHits.push(abs);
    else if (relLc.split("/").pop() === baseLc) baseHits.push(abs);
  }
  const toRel = (abs: string) => toPosix(abs.slice(root.length + 1));

  // Suffix match wins over basename match. Refuse to silently pick when more
  // than one file matches — old behaviour ("shortest path wins") could grab
  // the wrong file and was a latent bug.
  if (suffixHits.length === 1) return { kind: "ok", abs: suffixHits[0] };
  if (suffixHits.length > 1) {
    return { kind: "ambiguous", candidates: suffixHits.map(toRel) };
  }
  if (baseHits.length === 1) return { kind: "ok", abs: baseHits[0] };
  if (baseHits.length > 1) {
    return { kind: "ambiguous", candidates: baseHits.map(toRel) };
  }
  return { kind: "not-found" };
}

export async function GET(req: NextRequest) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }

  const target = req.nextUrl.searchParams.get("path");
  if (!target) {
    return NextResponse.json({ error: "missing path" }, { status: 400 });
  }

  const root = resolve(config.vaultRoot);
  const resolved = await resolveVaultPath(root, target);
  if (resolved.kind === "not-found") {
    return NextResponse.json({ ok: false, error: "not found" }, { status: 404 });
  }
  if (resolved.kind === "ambiguous") {
    // Refuse to guess. Surface the candidate list so the caller (chat UI / a
    // human pasting a wikilink) can disambiguate by full path.
    return NextResponse.json(
      { ok: false, error: "ambiguous", candidates: resolved.candidates },
      { status: 409 },
    );
  }
  const abs = resolved.abs;

  // Defense in depth: never serve anything outside the vault.
  if (abs !== root && !abs.startsWith(root + sep)) {
    return NextResponse.json({ ok: false, error: "forbidden" }, { status: 403 });
  }

  const ext = extname(abs).toLowerCase();
  const type = MIME[ext];
  if (!type) {
    return NextResponse.json({ ok: false, error: "unsupported file type" }, { status: 415 });
  }

  let size: number;
  try {
    size = (await stat(abs)).size;
  } catch {
    return NextResponse.json({ ok: false, error: "read failed" }, { status: 500 });
  }

  const baseHeaders: Record<string, string> = {
    "Content-Type": type,
    "Accept-Ranges": "bytes",
    "Cache-Control": "private, max-age=3600",
  };

  // SVG and PDF can execute scripts when loaded as top-level documents. Lock
  // them down so they can only be rendered passively (e.g. inside <img>) — no
  // inline scripts, no external network. Adding nosniff prevents a browser
  // from re-interpreting them as HTML based on payload sniffing.
  if (ext === ".svg" || ext === ".pdf") {
    baseHeaders["X-Content-Type-Options"] = "nosniff";
    baseHeaders["Content-Security-Policy"] =
      "default-src 'none'; img-src 'self' data:; style-src 'unsafe-inline'; sandbox";
  }

  const toWeb = (start?: number, end?: number) =>
    Readable.toWeb(
      createReadStream(abs, start === undefined ? {} : { start, end }),
    ) as unknown as ReadableStream<Uint8Array>;

  // Range request: browsers send these to seek <video>/<audio>. Reply 206 with
  // just the requested slice so a 200MB clip doesn't load whole into memory and
  // the scrubber actually works.
  const range = req.headers.get("range");
  if (range) {
    const m = /^bytes=(\d*)-(\d*)$/.exec(range.trim());
    if (m && (m[1] || m[2])) {
      let start: number;
      let end: number;
      if (!m[1]) {
        // suffix range: bytes=-N → final N bytes
        start = Math.max(0, size - parseInt(m[2], 10));
        end = size - 1;
      } else {
        start = parseInt(m[1], 10);
        end = m[2] ? parseInt(m[2], 10) : size - 1;
      }
      if (end >= size) end = size - 1;
      if (Number.isNaN(start) || Number.isNaN(end) || start > end || start >= size) {
        return new NextResponse(null, {
          status: 416,
          headers: { ...baseHeaders, "Content-Range": `bytes */${size}` },
        });
      }
      return new NextResponse(toWeb(start, end), {
        status: 206,
        headers: {
          ...baseHeaders,
          "Content-Range": `bytes ${start}-${end}/${size}`,
          "Content-Length": String(end - start + 1),
        },
      });
    }
  }

  // No (valid) range → stream the whole file.
  try {
    return new NextResponse(toWeb(), {
      status: 200,
      headers: { ...baseHeaders, "Content-Length": String(size) },
    });
  } catch {
    return NextResponse.json({ error: "read failed" }, { status: 500 });
  }
}
