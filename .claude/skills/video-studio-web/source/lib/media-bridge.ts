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

export async function urlToCompressedBase64(
  url: string,
  maxSide = 768,
  quality = 72,
): Promise<string> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`fetch image ${res.status}`);
  const input = Buffer.from(await res.arrayBuffer());
  const out = await sharp(input)
    .rotate() // respect EXIF orientation
    .resize(maxSide, maxSide, { fit: "inside", withoutEnlargement: true })
    .jpeg({ quality })
    .toBuffer();
  return out.toString("base64");
}
