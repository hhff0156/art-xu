import { NextRequest, NextResponse } from "next/server";
import { exec } from "node:child_process";
import { promisify } from "node:util";

export const dynamic = "force-dynamic";

const sh = promisify(exec);

// Only allow paths inside the vault's .claude/skills/ to prevent arbitrary open
const SKILLS_ROOT = process.env.VAULT_ROOT
  ? `${process.env.VAULT_ROOT}/.claude/skills`
  : null;

export async function GET(req: NextRequest) {
  const path = req.nextUrl.searchParams.get("path");
  if (!path) {
    return NextResponse.json({ error: "missing path" }, { status: 400 });
  }

  // Guard: path must be an absolute path inside skills root (or any absolute path when VAULT_PATH unset)
  if (SKILLS_ROOT && !path.startsWith(SKILLS_ROOT)) {
    return NextResponse.json({ error: "path not allowed" }, { status: 403 });
  }

  try {
    // macOS: open in Finder; falls back gracefully on other platforms via xdg-open
    const cmd = process.platform === "darwin"
      ? `open "${path.replace(/"/g, '\\"')}"`
      : `xdg-open "${path.replace(/"/g, '\\"')}"`;
    await sh(cmd);
    return NextResponse.json({ ok: true });
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}
