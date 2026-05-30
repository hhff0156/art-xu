/**
 * Canvas workflow persistence API (P3).
 *   GET  /api/canvas            → { workflows: [{name, updated}] }
 *   GET  /api/canvas?name=foo   → the saved workflow { name, nodes, edges, updated }
 *   POST /api/canvas            → { name, nodes, edges } → writes json + .canvas mirror
 */
import { NextResponse } from "next/server";
import { listWorkflows, loadWorkflow, saveWorkflow } from "@/lib/workflow-store";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const name = new URL(req.url).searchParams.get("name");
  if (name) {
    const wf = loadWorkflow(name);
    return wf ? NextResponse.json(wf) : NextResponse.json({ error: "workflow not found" }, { status: 404 });
  }
  return NextResponse.json({ workflows: listWorkflows() });
}

export async function POST(req: Request) {
  let body: { name?: string; nodes?: unknown[]; edges?: unknown[] };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  if (!body.name || typeof body.name !== "string") {
    return NextResponse.json({ error: "name required" }, { status: 400 });
  }
  const r = saveWorkflow(body.name, body.nodes ?? [], body.edges ?? []);
  return NextResponse.json({ ok: true, ...r });
}
