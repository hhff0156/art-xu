/**
 * POST /api/refine — local rule-based prompt refinement.
 *
 * No LLM call — keeps the app dependency-free (no need for claude CLI to be
 * running). Implements a tiny prompt enrichment recipe that bakes in the
 * lessons from skill A (video-prompt-craft):
 *   - Translate common Chinese terms to English shot-language tokens
 *   - Append the user-selected shot/style/lighting tokens
 *   - Add a baseline cinematic tail if none provided
 *
 * If the user wants real LLM refinement, they should open Claudian and use
 * the video-prompt-craft skill directly — much smarter than this rule engine.
 */
import { NextResponse } from "next/server";

export const dynamic = "force-dynamic";

interface RefineBody {
  prompt: string;
  shotLanguage?: string[];   // e.g. ["static shot", "dolly in"]
  style?: string[];          // e.g. ["cinematic", "golden hour", "35mm film grain"]
  characters?: Array<{ name: string; description: string }>;
}

// Tiny Chinese -> English shot lexicon (additive — we don't drop the original)
const ZH_HINTS: Array<[RegExp, string]> = [
  [/特写/g, "close-up"],
  [/中景/g, "medium shot"],
  [/远景|全景/g, "wide shot"],
  [/俯拍|俯视/g, "high angle"],
  [/仰拍|仰视/g, "low angle"],
  [/慢镜头|慢动作/g, "slow motion"],
  [/手持/g, "handheld"],
  [/跟拍/g, "tracking shot"],
  [/推进|推镜/g, "dolly in"],
  [/拉远|拉镜/g, "dolly out"],
  [/平移|横移/g, "pan"],
  [/环绕/g, "orbit shot"],
  [/黄昏|夕阳/g, "golden hour"],
  [/清晨|早晨/g, "soft morning light"],
  [/夜晚|夜色/g, "night scene, neon lighting"],
  [/电影感|电影质感/g, "cinematic"],
];

function looksChinese(s: string): boolean {
  return /[一-鿿]/.test(s);
}

export async function POST(req: Request) {
  let body: RefineBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  const original = (body.prompt ?? "").trim();
  if (!original) return NextResponse.json({ error: "prompt required" }, { status: 400 });

  const parts: string[] = [];

  // 1) Character preamble (if any)
  if (body.characters?.length) {
    const chDesc = body.characters
      .map((c) => `${c.name} (${c.description})`)
      .join(", ");
    parts.push(`Featuring ${chDesc}.`);
  }

  // 2) Original prompt (with bilingual hints appended)
  let prompt = original;
  if (looksChinese(prompt)) {
    const hints = new Set<string>();
    for (const [re, en] of ZH_HINTS) {
      if (re.test(prompt)) hints.add(en);
    }
    if (hints.size > 0) {
      prompt = `${prompt} — ${[...hints].join(", ")}`;
    }
  }
  parts.push(prompt);

  // 3) Shot language
  if (body.shotLanguage?.length) {
    parts.push(body.shotLanguage.join(", "));
  }

  // 4) Style tokens
  if (body.style?.length) {
    parts.push(body.style.join(", "));
  } else if (!/cinematic|film|photoreal|illustration/i.test(prompt)) {
    parts.push("cinematic");
  }

  const refined = parts.join(", ");
  return NextResponse.json({
    original,
    refined,
    applied: {
      shotLanguage: body.shotLanguage ?? [],
      style: body.style ?? [],
      characters: body.characters?.map((c) => c.name) ?? [],
    },
  });
}
