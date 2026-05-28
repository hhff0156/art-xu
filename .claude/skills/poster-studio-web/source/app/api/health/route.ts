/**
 * GET /api/health
 *
 * Probes MCP server (lists tools) and reports config.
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
      studioUser: config.studioUser || null,
      vaultRoot: config.vaultRoot || null,
    });
  } catch (e) {
    return NextResponse.json(
      {
        ok: false,
        error: (e as Error).message,
        studioUser: config.studioUser || null,
        vaultRoot: config.vaultRoot || null,
      },
      { status: 200 },
    );
  }
}
