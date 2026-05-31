/**
 * POST /api/canvas/register — 手动把某个已生成的产物收录进 图片URL.md / 视频URL.md。
 * 画布是试错面，默认不自动登记（CLAUDE.md 媒体规则#3）；用户点「📌 收录」才落表。
 */
import { NextResponse } from "next/server";
import { registerMedia } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function POST(req: Request) {
  let body: { url?: string; kind?: "image" | "video"; description?: string; model?: string; poster?: string };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  if (!body.url || (body.kind !== "image" && body.kind !== "video")) {
    return NextResponse.json({ error: "url + kind(image|video) required" }, { status: 400 });
  }
  try {
    await registerMedia({ kind: body.kind, url: body.url, description: body.description ?? "", model: body.model ?? "", poster: body.poster });
    return NextResponse.json({ ok: true });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
