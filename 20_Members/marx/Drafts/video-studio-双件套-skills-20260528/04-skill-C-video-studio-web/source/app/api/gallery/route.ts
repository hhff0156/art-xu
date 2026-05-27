/**
 * GET /api/gallery — read persisted gallery.jsonl, newest first.
 *
 * Query:
 *   limit       (default 200)
 *   kind        filter image | video
 */
import { NextResponse } from "next/server";
import { loadGallery } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const url = new URL(req.url);
  const limit = Number(url.searchParams.get("limit") ?? "200");
  const kind = url.searchParams.get("kind") as "image" | "video" | null;

  try {
    let entries = loadGallery(limit);
    if (kind === "image" || kind === "video") {
      entries = entries.filter((e) => e.kind === kind);
    }
    return NextResponse.json({ entries });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message, entries: [] });
  }
}
