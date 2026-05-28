/**
 * GET  /api/styles                  — list 视觉风格.md notes in vault
 * GET  /api/styles?path=<rel-path>  — read one note's content
 */

import { NextResponse } from "next/server";
import { listVaultStyleNotes, readVaultStyleNote } from "@/lib/vault";
import { config } from "@/lib/config";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const url = new URL(req.url);
  const relPath = url.searchParams.get("path");
  if (!config.vaultRoot) {
    return NextResponse.json({ error: "VAULT_ROOT not configured" }, { status: 500 });
  }
  if (relPath) {
    const r = readVaultStyleNote(config.vaultRoot, relPath);
    if (!r.ok) return NextResponse.json({ error: r.error }, { status: 404 });
    return NextResponse.json({ path: relPath, content: r.content });
  }
  const notes = listVaultStyleNotes(config.vaultRoot);
  return NextResponse.json({ notes });
}
