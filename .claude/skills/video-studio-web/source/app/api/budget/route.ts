/** GET /api/budget — today's spend vs daily cap (UI badge + agent pre-flight). */
import { NextResponse } from "next/server";
import { readBudget } from "@/lib/budget";

export const dynamic = "force-dynamic";

export async function GET() {
  const b = readBudget();
  return NextResponse.json({ ...b, remainingUsd: Math.max(0, b.capUsd - b.spentUsd) });
}
