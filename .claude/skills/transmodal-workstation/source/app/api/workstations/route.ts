/**
 * CRUD for the left-rail launcher list.
 *
 *   GET    /api/workstations            → { workstations: [...] }  (seeds on first run)
 *   POST   /api/workstations            → add one  { label, url, emoji?, group?, kind? }
 *   DELETE /api/workstations?id=<id>    → remove one
 *
 * Data lives in {runtimeDir}/workstations.json (see lib/workstations).
 */
import { NextResponse } from "next/server";
import { assertVaultRoot } from "@/lib/config";
import {
  readWorkstations,
  writeWorkstations,
  type Workstation,
} from "@/lib/workstations";

export const dynamic = "force-dynamic";

/** Accept "3050" → http://localhost:3050, "localhost:3050" → http://…, or a
 *  full http(s) URL as-is. Returns null when nothing usable was given. */
function normalizeUrl(input: string): string | null {
  const v = input.trim();
  if (!v) return null;
  if (/^\d{2,5}$/.test(v)) return `http://localhost:${v}`;
  if (/^https?:\/\//i.test(v)) return v;
  return `http://${v}`;
}

/** ASCII-only slug for the id. CJK labels (most of ours) collapse to "" and
 *  fall back to "ws" — the human-readable name lives in `label`, the id only
 *  needs to be a stable, URL-safe handle (it rides in ?id= on delete). */
function slug(label: string): string {
  const s = label
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 24);
  return s || "ws";
}

export async function GET() {
  try {
    assertVaultRoot();
    const workstations = await readWorkstations();
    return NextResponse.json({ workstations });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}

export async function POST(req: Request) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  let body: Record<string, unknown>;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }

  const label = String(body.label ?? "").trim();
  const url = normalizeUrl(String(body.url ?? ""));
  if (!label) return NextResponse.json({ error: "缺少名称" }, { status: 400 });
  if (!url) return NextResponse.json({ error: "缺少有效 URL 或端口" }, { status: 400 });

  const kind: Workstation["kind"] = body.kind === "chat" ? "chat" : "app";
  const group: Workstation["group"] = body.group === "main" ? "main" : "other";
  const emoji = (String(body.emoji ?? "").trim() || "🧩").slice(0, 4);

  try {
    const list = await readWorkstations();
    const id = `${slug(label)}-${Math.random().toString(36).slice(2, 7)}`;
    const ws: Workstation = { id, label, emoji, url, group, kind };
    list.push(ws);
    await writeWorkstations(list);
    return NextResponse.json({ ok: true, workstation: ws });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}

export async function DELETE(req: Request) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  const id = new URL(req.url).searchParams.get("id");
  if (!id) return NextResponse.json({ error: "缺少 id" }, { status: 400 });

  try {
    const list = await readWorkstations();
    const next = list.filter((w) => w.id !== id);
    if (next.length === list.length) {
      return NextResponse.json({ error: "未找到该工作台" }, { status: 404 });
    }
    await writeWorkstations(next);
    return NextResponse.json({ ok: true });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
