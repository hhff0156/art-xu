/**
 * GET /api/tasks/[id]    — poll for status
 * DELETE /api/tasks/[id] — abort an in-flight task
 */
import { NextResponse } from "next/server";
import { getTask, abortTask, meanElapsedS } from "@/lib/tasks";

export const dynamic = "force-dynamic";

export async function GET(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const t = getTask(id);
  if (!t) return NextResponse.json({ error: "task not found" }, { status: 404 });

  const elapsed_s = Math.round(((t.completedAt ?? Date.now()) - t.startedAt) / 1000);
  const mean = meanElapsedS(t.tool);

  return NextResponse.json({
    id: t.id,
    kind: t.kind,
    tool: t.tool,
    status: t.status,
    prompt: t.prompt,
    params: t.params,
    poster: t.poster,
    characters: t.characters,
    url: t.url,
    error: t.error,
    startedAt: t.startedAt,
    completedAt: t.completedAt,
    elapsed_s,
    mean_elapsed_s: mean,
  });
}

export async function DELETE(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const ok = abortTask(id);
  return NextResponse.json({ aborted: ok });
}
