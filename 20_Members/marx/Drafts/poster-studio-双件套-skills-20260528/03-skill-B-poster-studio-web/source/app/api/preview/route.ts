/**
 * POST /api/preview
 *
 * Builds the final English prompt + 7-block breakdown WITHOUT calling MCP.
 * Lets the UI show the user what will be sent before they pay for generation.
 *
 * Request body: BuildBriefInput  (see lib/poster-prompt.ts)
 *   { story_title, logline, genre, director_anchor, key_object, aspect, ... }
 *
 * Returns:
 *   {
 *     prompt: string,
 *     blocks: { summary, subject, action, secondary, setting, lighting, framing },
 *     tuple:  { palette, lighting, visualAnchor, typography },
 *     aspect: { size, description, titlePlacement, useCase, tag },
 *     estimatedTokens: number
 *   }
 */

import { NextResponse } from "next/server";
import { buildPrompt, BuildBriefInput, GENRES, DIRECTORS } from "@/lib/poster-prompt";

export const dynamic = "force-dynamic";

export async function POST(req: Request) {
  let body: BuildBriefInput;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  if (!body.story_title || !body.logline || !body.genre || !body.director_anchor || !body.key_object || !body.aspect) {
    return NextResponse.json(
      { error: "story_title, logline, genre, director_anchor, key_object, aspect are required" },
      { status: 400 },
    );
  }
  if (!GENRES.includes(body.genre as (typeof GENRES)[number])) {
    return NextResponse.json({ error: `unknown genre: ${body.genre}` }, { status: 400 });
  }
  if (!DIRECTORS.includes(body.director_anchor as (typeof DIRECTORS)[number])) {
    return NextResponse.json({ error: `unknown director: ${body.director_anchor}` }, { status: 400 });
  }
  const result = buildPrompt(body);
  return NextResponse.json(result);
}
