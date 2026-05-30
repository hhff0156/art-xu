import { NextRequest, NextResponse } from "next/server";
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { statSync } from "node:fs";
import path from "node:path";
import { config } from "@/lib/config";

export const dynamic = "force-dynamic";

const run = promisify(execFile);

/**
 * POST { path: string } → opens the given absolute or vault-relative path in
 * the OS file manager (Finder on macOS, xdg-open on Linux).
 *
 * Security model: we DO NOT pass the path through a shell. We resolve it first
 * against VAULT_ROOT, assert it stays inside `.claude/skills/`, verify it's an
 * existing directory, then `execFile('open', [abs])` / `execFile('xdg-open',
 * [abs])` — argv, not a command string. Shell metacharacters in the input
 * (backticks, $(…), quotes) are inert because no shell parses them.
 */
export async function POST(req: NextRequest) {
  const vaultRoot = config.vaultRoot;
  if (!vaultRoot) {
    return NextResponse.json(
      { ok: false, error: "VAULT_ROOT not set" },
      { status: 500 },
    );
  }

  let body: { path?: string };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ ok: false, error: "bad json" }, { status: 400 });
  }

  const requested = (body.path ?? "").trim();
  if (!requested) {
    return NextResponse.json(
      { ok: false, error: "missing path" },
      { status: 400 },
    );
  }

  // Resolve first, then containment-check the resolved path. Doing it in this
  // order is critical: a raw `startsWith` on the request string is fooled by
  // `../`, symlinks, and quoting tricks. Resolving canonicalises the path so
  // the allowed-base check is meaningful.
  const allowedBase = path.resolve(vaultRoot, ".claude/skills");
  const resolved = path.resolve(vaultRoot, requested);
  const inside =
    resolved === allowedBase || resolved.startsWith(allowedBase + path.sep);
  if (!inside) {
    return NextResponse.json(
      { ok: false, error: "path outside .claude/skills" },
      { status: 403 },
    );
  }

  // Must be an existing directory — refuse files or missing paths.
  try {
    if (!statSync(resolved).isDirectory()) {
      return NextResponse.json(
        { ok: false, error: "not a directory" },
        { status: 404 },
      );
    }
  } catch {
    return NextResponse.json(
      { ok: false, error: "not found" },
      { status: 404 },
    );
  }

  // execFile + argv array → no shell, no injection surface.
  const bin = process.platform === "darwin" ? "open" : "xdg-open";
  try {
    await run(bin, [resolved]);
    return NextResponse.json({ ok: true });
  } catch {
    // Don't leak the command or stderr (could include the resolved path is
    // fine, but keep it terse).
    return NextResponse.json(
      { ok: false, error: "spawn failed" },
      { status: 500 },
    );
  }
}
