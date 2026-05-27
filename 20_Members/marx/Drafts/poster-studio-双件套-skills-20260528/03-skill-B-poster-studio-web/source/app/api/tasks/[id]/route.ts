/**
 * GET /api/tasks/[id]    — poll task status
 * DELETE /api/tasks/[id] — abort running task
 */

import { NextResponse } from "next/server";
import { getTask, abortTask, meanElapsedS } from "@/lib/tasks";

export const dynamic = "force-dynamic";

export async function GET(_req: Request, ctx: { params: Promise<{ id: string }> }) {
  const { id } = await ctx.params;
  const t = getTask(id);
  if (!t) {
    return NextResponse.json({ error: "task not found" }, { status: 404 });
  }
  const elapsed_s = Math.round(((t.completedAt ?? Date.now()) - t.startedAt) / 1000);
  return NextResponse.json({
    id: t.id,
    kind: t.kind,
    tool: t.tool,
    status: t.status,
    startedAt: t.startedAt,
    completedAt: t.completedAt,
    elapsed_s,
    mean_elapsed_s: meanElapsedS(t.tool),
    url: t.url,
    poster: t.poster,
    error: t.error,
    aspect_tag: t.aspect_tag,
    story_title: t.story_title,
    genre: t.genre,
    prompt: t.prompt,
    params: t.params,
  });
}

export async function DELETE(_req: Request, ctx: { params: Promise<{ id: string }> }) {
  const { id } = await ctx.params;
  const ok = abortTask(id);
  return NextResponse.json({ ok });
}
