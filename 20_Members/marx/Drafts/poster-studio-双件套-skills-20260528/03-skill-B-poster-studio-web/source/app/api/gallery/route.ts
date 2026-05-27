/**
 * GET /api/gallery       — list past gallery entries (newest first)
 *
 * Query params:
 *   ?kind=image|video           — filter
 *   ?genre=<exact match>        — filter
 *   ?story=<exact match>        — filter
 *   ?aspect=<tag substr>        — filter by aspect_tag substring
 *   ?limit=<n>                  — default 200
 */

import { NextResponse } from "next/server";
import { loadGallery } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const url = new URL(req.url);
  const kind = url.searchParams.get("kind");
  const genre = url.searchParams.get("genre");
  const story = url.searchParams.get("story");
  const aspect = url.searchParams.get("aspect");
  const limit = Number(url.searchParams.get("limit") ?? "200");

  let entries = loadGallery(limit);
  if (kind) entries = entries.filter((e) => e.kind === kind);
  if (genre) entries = entries.filter((e) => e.genre === genre);
  if (story) entries = entries.filter((e) => e.story_title === story);
  if (aspect) entries = entries.filter((e) => (e.aspect_tag ?? "").includes(aspect));

  return NextResponse.json({ entries });
}
