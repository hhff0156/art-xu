/**
 * Persist a single conversation's history to a vault markdown file so OTHER
 * conversations (in the same browser, by URL hash `#conv=XXX`) can Read it.
 *
 * The chat backend (claude CLI) already has the Read tool — we don't need a
 * new MCP tool, just put each conv's transcript somewhere on disk and teach
 * the model the path convention (done in `app/api/chat/route.ts` system
 * prompt).
 *
 * Lands at:
 *   {VAULT_ROOT}/20_Members/{WORKSTATION_USER}/.workstation/convs/{convId}.md
 *
 * `.workstation/` is gitignored — per-host runtime data, not for sharing.
 */

import { NextResponse } from "next/server";
import { promises as fs } from "node:fs";
import path from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

export const dynamic = "force-dynamic";

interface PersistMessage {
  role: "user" | "assistant" | "system";
  content: string;
  ts?: number;
}

interface PersistBody {
  convId?: string;
  messages?: PersistMessage[];
}

// UUID v4 is 36 chars; "default" / legacy ids are shorter. Cap at 64 to
// reject anything absurd while staying permissive.
const SAFE_ID = /^[\w-]{1,64}$/;
// Same constraint we put on WORKSTATION_USER folder names — alphanumeric +
// dash/underscore + dot (for usernames like `marx.zhao`). No slashes, no `..`.
const SAFE_USER = /^[\w.-]{1,64}$/;

export async function POST(req: Request) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  let body: PersistBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }

  const convId = body.convId ?? "default";
  if (!SAFE_ID.test(convId)) {
    return NextResponse.json({ error: "invalid convId" }, { status: 400 });
  }
  const messages = body.messages ?? [];
  if (messages.length === 0) {
    return NextResponse.json({ ok: true, skipped: "empty" });
  }

  const user = (process.env.WORKSTATION_USER || "").trim();
  if (!user) {
    // Refuse to write — _anon would pollute 20_Members/ for the team.
    return NextResponse.json(
      { error: "WORKSTATION_USER not set; cannot persist conv history" },
      { status: 400 },
    );
  }
  if (!SAFE_USER.test(user)) {
    return NextResponse.json({ error: "invalid WORKSTATION_USER" }, { status: 500 });
  }

  const dir = path.join(
    config.vaultRoot,
    "20_Members",
    user,
    ".workstation",
    "convs",
  );
  await fs.mkdir(dir, { recursive: true });

  const firstUser = messages.find((m) => m.role === "user");
  const rawTitle = (firstUser?.content ?? "(empty)").slice(0, 40).replace(/\n/g, " ");
  const title = JSON.stringify(rawTitle); // YAML-safe quoting
  const updated = new Date().toISOString();

  const fm = [
    "---",
    `conv_id: ${convId}`,
    `title: ${title}`,
    `updated: ${updated}`,
    `message_count: ${messages.length}`,
    "---",
    "",
    `# ${convId}`,
    "",
  ].join("\n");

  const body_ = messages
    .map((m) => {
      const who = m.role === "user" ? "用户" : m.role === "assistant" ? "工作台" : "系统";
      const ts = m.ts
        ? new Date(m.ts).toISOString().slice(0, 16).replace("T", " ")
        : "";
      const head = ts ? `## ${who} [${ts}]` : `## ${who}`;
      const text = (m.content ?? "").trim() || "(空)";
      return `${head}\n\n${text}\n`;
    })
    .join("\n");

  const file = path.join(dir, `${convId}.md`);
  // Atomic-ish write: write to temp + rename. Avoids half-written files when
  // the next setState fires before this one finishes.
  const tmp = `${file}.tmp-${process.pid}-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
  await fs.writeFile(tmp, fm + body_, "utf8");
  try {
    await fs.rename(tmp, file);
  } catch (e) {
    // Concurrent persist race: with multiple tabs debouncing, two requests
    // may try to land at nearly the same time. Next.js dev-mode file watcher
    // can also race with our tmp. Either way, fall back to a direct overwrite —
    // we're already past the "half-written" window since writeFile resolved.
    if ((e as NodeJS.ErrnoException).code === "ENOENT") {
      await fs.writeFile(file, fm + body_, "utf8");
    } else {
      throw e;
    }
  }

  return NextResponse.json({
    ok: true,
    file: path.relative(config.vaultRoot, file),
  });
}
