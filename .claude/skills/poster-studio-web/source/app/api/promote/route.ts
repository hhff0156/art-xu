/**
 * POST /api/promote
 *
 * "Pin to vault registry":  append one row to 图片URL.md or 视频URL.md
 * per CLAUDE.md §媒体工作流.
 *
 * Request body:
 *   {
 *     kind: "image" | "video",
 *     url: string,
 *     description: string,
 *     model: string,
 *     poster?: string,    // optional, for video
 *   }
 *
 * Returns:
 *   { ok: true, path: <relative-to-vault-root> } on success
 */

import { NextResponse } from "next/server";
import { registerMedia } from "@/lib/vault";
import path from "node:path";
import { config } from "@/lib/config";

export const dynamic = "force-dynamic";

interface PromoteBody {
  kind: "image" | "video";
  url: string;
  description: string;
  model: string;
  poster?: string;
}

export async function POST(req: Request) {
  let body: PromoteBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  if (!body.kind || !body.url || !body.model) {
    return NextResponse.json({ error: "kind, url, model required" }, { status: 400 });
  }
  if (body.kind !== "image" && body.kind !== "video") {
    return NextResponse.json({ error: "kind must be 'image' or 'video'" }, { status: 400 });
  }
  try {
    const written = await registerMedia({
      kind: body.kind,
      url: body.url,
      description: body.description ?? "",
      model: body.model,
      poster: body.poster,
    });
    if (!written) {
      return NextResponse.json(
        { error: "STUDIO_USER not configured; cannot write registry" },
        { status: 400 },
      );
    }
    // Return path relative to vault root for nicer UI display
    const rel = config.vaultRoot
      ? path.relative(config.vaultRoot, written)
      : written;
    return NextResponse.json({ ok: true, path: rel });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
