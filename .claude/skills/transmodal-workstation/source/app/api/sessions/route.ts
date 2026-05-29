/**
 * Conversation index for the left rail's "会话" section.
 *
 *   GET    /api/sessions            → { sessions: [{id,title,updated,messageCount}] }
 *   DELETE /api/sessions?id=<conv>  → delete that conversation's .md
 *
 * Source of truth is the per-conv markdown that api/chat/persist already writes
 * to {runtimeDir}/convs/{convId}.md (with conv_id / title / updated /
 * message_count frontmatter). We just enumerate + parse the frontmatter.
 */
import { NextResponse } from "next/server";
import { promises as fs } from "node:fs";
import path from "node:path";
import { assertVaultRoot } from "@/lib/config";
import { runtimeDir } from "@/lib/runtime";

export const dynamic = "force-dynamic";

// Mirror api/chat/persist's convId constraint.
const SAFE_ID = /^[\w-]{1,64}$/;

interface SessionMeta {
  id: string;
  title: string;
  updated: string;
  messageCount: number;
}

/** Minimal frontmatter parser — only the flat `key: value` lines persist
 *  writes, and `title` is JSON-quoted there, so JSON.parse round-trips it. */
function parseFrontmatter(text: string): Record<string, string> {
  const m = text.match(/^---\n([\s\S]*?)\n---/);
  const out: Record<string, string> = {};
  if (!m) return out;
  for (const line of m[1].split("\n")) {
    const i = line.indexOf(":");
    if (i === -1) continue;
    const key = line.slice(0, i).trim();
    let val = line.slice(i + 1).trim();
    if (
      (val.startsWith('"') && val.endsWith('"')) ||
      (val.startsWith("'") && val.endsWith("'"))
    ) {
      try {
        val = JSON.parse(val);
      } catch {
        val = val.slice(1, -1);
      }
    }
    out[key] = val;
  }
  return out;
}

export async function GET() {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  let dir: string;
  try {
    dir = path.join(runtimeDir(), "convs");
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  let files: string[];
  try {
    files = await fs.readdir(dir);
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code === "ENOENT") {
      return NextResponse.json({ sessions: [] }); // no convs yet
    }
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  const sessions: SessionMeta[] = [];
  for (const f of files) {
    if (!f.endsWith(".md")) continue;
    const fallbackId = f.slice(0, -3);
    try {
      const text = await fs.readFile(path.join(dir, f), "utf8");
      const fm = parseFrontmatter(text);
      sessions.push({
        id: fm.conv_id || fallbackId,
        title: fm.title || fallbackId,
        updated: fm.updated || "",
        messageCount: Number(fm.message_count || 0),
      });
    } catch {
      /* skip unreadable file */
    }
  }
  // Newest first. ISO timestamps sort lexicographically.
  sessions.sort((a, b) => (a.updated < b.updated ? 1 : a.updated > b.updated ? -1 : 0));
  return NextResponse.json({ sessions });
}

export async function DELETE(req: Request) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  const id = new URL(req.url).searchParams.get("id");
  if (!id || !SAFE_ID.test(id)) {
    return NextResponse.json({ error: "invalid id" }, { status: 400 });
  }

  try {
    const convsDir = path.join(runtimeDir(), "convs");
    const src = path.join(convsDir, `${id}.md`);
    const trashDir = path.join(convsDir, ".trash");
    await fs.mkdir(trashDir, { recursive: true });
    // Soft delete: move the mirror into .trash/ rather than unlinking, so a
    // mistaken delete is recoverable. (The conversation's content also stays in
    // the browser's localStorage — reopening the conv URL re-persists a fresh
    // .md.) The GET above only lists *.md directly in convs/, so .trash/ is
    // naturally excluded from the session list.
    await fs.rename(src, path.join(trashDir, `${id}.md`));
    return NextResponse.json({ ok: true, trashed: true });
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code === "ENOENT") {
      return NextResponse.json({ ok: true, note: "already gone" });
    }
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
