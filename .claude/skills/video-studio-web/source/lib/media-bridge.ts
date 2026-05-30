/**
 * Server-side image fetch + compress for the image→video bridge.
 *
 * Why server-side: the browser can't fetch a COS image into a <canvas> for
 * compression because COS objects don't send CORS headers (the <img> renders
 * fine, but fetch(mode:"cors") throws "Failed to fetch"). Node fetch has no CORS
 * restriction, so we resolve the URL here. sharp keeps the base64 well under the
 * nginx ~1MB cap (longest side ≤768, JPEG q72).
 */
import sharp from "sharp";

// #3 只放行我们自己的 COS 桶（+ localhost 的 public/composed），堵住 agent 传任意 URL 造成的 SSRF。
const COS_HOST = /^trbucket-\d+\.cos\.[a-z0-9-]+\.myqcloud\.com$/i;
const MAX_BYTES = 20 * 1024 * 1024; // 20MB 硬上限（防 OOM / 拖死进程）
const FETCH_TIMEOUT_MS = 15_000;

/** 媒体 URL allowlist：仅 COS 桶域 / localhost。可被 run-route 的 resultUrl 与 generate 的 image_url 复用。 */
export function isAllowedMediaUrl(raw: string): boolean {
  let u: URL;
  try { u = new URL(raw); } catch { return false; }
  if (u.protocol !== "https:" && u.protocol !== "http:") return false;
  if (COS_HOST.test(u.hostname)) return true;
  if (u.hostname === "localhost" || u.hostname === "127.0.0.1") return true;
  return false;
}

export async function urlToCompressedBase64(
  url: string,
  maxSide = 768,
  quality = 72,
): Promise<string> {
  if (!isAllowedMediaUrl(url)) throw new Error(`URL 不在允许域内（仅 COS / localhost）：${url.slice(0, 80)}`);
  const res = await fetch(url, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
  if (!res.ok) throw new Error(`fetch image ${res.status}`);
  const ct = res.headers.get("content-type") || "";
  if (!ct.startsWith("image/")) throw new Error(`非图片 Content-Type：${ct || "(空)"}`);
  const declared = Number(res.headers.get("content-length") || 0);
  if (declared && declared > MAX_BYTES) throw new Error(`图片过大：${declared} > ${MAX_BYTES}`);
  const input = Buffer.from(await res.arrayBuffer());
  if (input.byteLength > MAX_BYTES) throw new Error(`图片过大：${input.byteLength} > ${MAX_BYTES}`);
  const out = await sharp(input)
    .rotate() // respect EXIF orientation
    .resize(maxSide, maxSide, { fit: "inside", withoutEnlargement: true })
    .jpeg({ quality })
    .toBuffer();
  return out.toString("base64");
}
