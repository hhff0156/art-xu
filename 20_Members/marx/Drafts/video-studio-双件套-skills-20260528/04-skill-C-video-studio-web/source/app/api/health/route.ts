/**
 * GET /api/health — probe vault-media MCP connectivity.
 *
 * Used by the UI on first render to display "MCP ✓" or an error.
 */
import { NextResponse } from "next/server";
import { listMcpTools } from "@/lib/vault-media";
import { config } from "@/lib/config";

export const dynamic = "force-dynamic";

export async function GET() {
  try {
    const tools = await listMcpTools();
    return NextResponse.json({
      ok: true,
      tools,
      studioUser: config.studioUser,
      vaultRoot: config.vaultRoot,
    });
  } catch (e) {
    return NextResponse.json(
      {
        ok: false,
        error: (e as Error).message,
        studioUser: config.studioUser,
        vaultRoot: config.vaultRoot,
      },
      { status: 200 }, // health endpoint always 200; UI checks .ok
    );
  }
}
