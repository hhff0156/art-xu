/**
 * Compose multiple video clips into a single mp4 via system ffmpeg.
 *
 * Why server-side ffmpeg, not ffmpeg.wasm?
 *   - System ffmpeg is 10-20x faster (native hardware decode/encode)
 *   - The clips are already on the server (we download from COS)
 *   - No COOP/COEP headers headache that ffmpeg.wasm requires
 *
 * Drawback: requires the user to `brew install ffmpeg` / `apt install ffmpeg`.
 * We detect at runtime and surface a clean error in the UI when missing.
 *
 * Pipeline:
 *   1. Download each input URL to a temp dir
 *   2. Build a concat list file:  file '/tmp/x/0.mp4'\nfile '/tmp/x/1.mp4'
 *   3. Run ffmpeg -f concat -safe 0 -i list -c copy out.mp4
 *      -> "copy" mode is instant (no re-encode) BUT requires inputs to share
 *         codec/resolution/fps. Seedance/Veo outputs are uniform enough that
 *         this works ~95% of the time. If concat copy fails, we fall back to
 *         a re-encode (slower but bulletproof).
 *   4. Move output to <source>/public/composed/<id>.mp4 (Next.js serves it)
 */

import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import { promisify } from "node:util";
import { pipeline } from "node:stream/promises";

const FFMPEG_BIN = process.env.FFMPEG_PATH || "ffmpeg";

export async function ffmpegAvailable(): Promise<{ ok: boolean; version?: string; error?: string }> {
  return new Promise((resolve) => {
    try {
      const p = spawn(FFMPEG_BIN, ["-version"]);
      let stdout = "";
      let stderr = "";
      p.stdout.on("data", (b: Buffer) => (stdout += b.toString("utf-8")));
      p.stderr.on("data", (b: Buffer) => (stderr += b.toString("utf-8")));
      p.on("error", (e) => resolve({ ok: false, error: e.message }));
      p.on("close", (code) => {
        if (code === 0) {
          const m = stdout.match(/ffmpeg version (\S+)/);
          resolve({ ok: true, version: m?.[1] ?? "unknown" });
        } else {
          resolve({ ok: false, error: `ffmpeg exited ${code}: ${stderr.slice(0, 200)}` });
        }
      });
    } catch (e) {
      resolve({ ok: false, error: (e as Error).message });
    }
  });
}

async function downloadTo(url: string, dest: string, signal?: AbortSignal): Promise<void> {
  // 1) Relative URL like "/composed/foo.mp4" or "/anything/foo.mp4" => served from
  //    Next.js public/. We can just copy the file from disk; faster + no HTTP needed.
  if (url.startsWith("/") && !url.startsWith("//")) {
    const localSrc = path.join(process.cwd(), "public", url);
    if (!fs.existsSync(localSrc)) {
      throw new Error(`local file not found: ${localSrc} (url ${url})`);
    }
    await fs.promises.copyFile(localSrc, dest);
    return;
  }
  // 2) Absolute http(s) URL => fetch + stream to disk
  const res = await fetch(url, { signal });
  if (!res.ok) throw new Error(`download ${url} failed: HTTP ${res.status}`);
  if (!res.body) throw new Error(`download ${url} failed: no body`);
  // res.body is a web stream; convert to a node readable
  const { Readable } = await import("node:stream");
  // @ts-expect-error -- fromWeb signature differs by Node version
  const nodeStream = Readable.fromWeb(res.body);
  await pipeline(nodeStream, fs.createWriteStream(dest));
}

interface ComposeArgs {
  urls: string[];
  outId: string;             // file name without extension
  publicDir: string;         // <source>/public/composed/
  tmpDir: string;            // /tmp/video-studio-compose/<id>/
  reencode?: boolean;        // force re-encode (slower, robust)
  signal?: AbortSignal;
  onProgress?: (msg: string) => void;
}

export interface ComposeResult {
  outPath: string;           // absolute path on disk
  publicUrl: string;         // URL for browser: /composed/<id>.mp4
  bytes: number;
  durationMs: number;
}

export async function composeClips(args: ComposeArgs): Promise<ComposeResult> {
  const { urls, outId, publicDir, tmpDir, reencode, signal, onProgress } = args;
  const t0 = Date.now();

  if (urls.length < 1) throw new Error("need at least 1 url");
  fs.mkdirSync(tmpDir, { recursive: true });
  fs.mkdirSync(publicDir, { recursive: true });

  // 1. Download all
  const localPaths: string[] = [];
  for (let i = 0; i < urls.length; i++) {
    onProgress?.(`下载 ${i + 1}/${urls.length} …`);
    const ext = guessExt(urls[i]);
    const local = path.join(tmpDir, `${i}.${ext}`);
    await downloadTo(urls[i], local, signal);
    localPaths.push(local);
  }

  // 2. Build concat list
  const listPath = path.join(tmpDir, "concat.txt");
  const listBody = localPaths.map((p) => `file '${p.replace(/'/g, "'\\''")}'`).join("\n");
  fs.writeFileSync(listPath, listBody, "utf-8");

  // 3. Run ffmpeg
  const outPath = path.join(publicDir, `${outId}.mp4`);
  const args1 = [
    "-y",                              // overwrite
    "-f", "concat",
    "-safe", "0",
    "-i", listPath,
    ...(reencode
      ? ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-b:a", "128k"]
      : ["-c", "copy"]),
    "-movflags", "+faststart",
    outPath,
  ];
  onProgress?.(`ffmpeg 拼接中 …${reencode ? "(重编码)" : "(快速 copy)"}`);
  await runFfmpeg(args1, signal);

  // Fallback: if -c copy produced a file that's tiny or empty, try re-encode
  const stat = fs.statSync(outPath);
  if (!reencode && stat.size < 1024) {
    onProgress?.("快速拼接失败,回退到重编码 …");
    fs.rmSync(outPath, { force: true });
    return composeClips({ ...args, reencode: true });
  }

  return {
    outPath,
    publicUrl: `/composed/${outId}.mp4`,
    bytes: stat.size,
    durationMs: Date.now() - t0,
  };
}

function guessExt(url: string): string {
  const m = url.toLowerCase().match(/\.(mp4|webm|mov|m4v)(\?|$)/);
  return m?.[1] ?? "mp4";
}

function runFfmpeg(args: string[], signal?: AbortSignal): Promise<void> {
  return new Promise((resolve, reject) => {
    const p = spawn(FFMPEG_BIN, args, { stdio: ["ignore", "pipe", "pipe"] });
    let stderr = "";
    p.stderr.on("data", (b: Buffer) => (stderr += b.toString("utf-8")));
    const onAbort = () => {
      try { p.kill("SIGTERM"); } catch {}
      setTimeout(() => { try { p.kill("SIGKILL"); } catch {} }, 2000);
    };
    if (signal) signal.addEventListener("abort", onAbort);
    p.on("error", (e) => reject(new Error(`ffmpeg spawn failed: ${e.message}`)));
    p.on("close", (code) => {
      if (signal) signal.removeEventListener("abort", onAbort);
      if (code === 0) resolve();
      else reject(new Error(`ffmpeg exited ${code}: ${stderr.slice(-600)}`));
    });
  });
}

/**
 * Try a few common locations to find ffmpeg if PATH doesn't have it.
 * Returns the binary path or null.
 */
export function findFfmpeg(): string | null {
  if (process.env.FFMPEG_PATH) return process.env.FFMPEG_PATH;
  const candidates = [
    "/opt/homebrew/bin/ffmpeg",       // mac arm64 brew
    "/usr/local/bin/ffmpeg",          // mac x64 brew / linux
    "/usr/bin/ffmpeg",                // linux apt
    "C:\\ffmpeg\\bin\\ffmpeg.exe",    // windows manual
  ];
  for (const c of candidates) {
    try {
      if (fs.existsSync(c)) return c;
    } catch {}
  }
  return null;
}
