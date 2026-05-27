import { NextResponse } from "next/server";
import { exec } from "node:child_process";
import { promisify } from "node:util";

export const dynamic = "force-dynamic";

const sh = promisify(exec);
const CLAUDE_BIN = process.env.CLAUDE_BIN ?? "claude";

export async function GET() {
  try {
    const { stdout } = await sh(`${CLAUDE_BIN} --version`, { timeout: 5000 });
    const version = stdout.trim();
    return NextResponse.json({
      backend: `claude CLI · ${version}`,
      ready: true,
    });
  } catch (e) {
    return NextResponse.json({
      backend: `claude CLI not found (${CLAUDE_BIN})`,
      ready: false,
      error: (e as Error).message,
    });
  }
}
