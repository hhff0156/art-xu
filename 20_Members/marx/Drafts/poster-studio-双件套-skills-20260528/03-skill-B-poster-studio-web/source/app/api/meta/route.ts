/**
 * GET /api/meta
 *
 * Exposes the enums + lookup tables the React client needs:
 *   genres, directors, recommended-directors per genre, aspect specs, motion presets.
 *
 * Client uses this to build the dropdowns + recommendation hints without
 * duplicating the data tables.
 */

import { NextResponse } from "next/server";
import {
  GENRES,
  DIRECTORS,
  RECOMMENDED_DIRECTORS,
  ASPECT_SPECS,
  MOTION_PRESETS,
} from "@/lib/poster-prompt";

export const dynamic = "force-dynamic";

export async function GET() {
  return NextResponse.json({
    genres: GENRES,
    directors: DIRECTORS,
    recommended: RECOMMENDED_DIRECTORS,
    aspects: ASPECT_SPECS,
    motion_presets: MOTION_PRESETS.map((p) => ({
      id: p.id,
      label_zh: p.label_zh,
      label_en: p.label_en,
      best_for: p.best_for,
    })),
  });
}
