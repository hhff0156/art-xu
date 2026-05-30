/**
 * Daily spend guardrail for paid generations (UI + Agent API share one cap).
 *
 * Cap: STUDIO_DAILY_BUDGET_USD env (default 100). Spend is tracked per UTC day in
 *   {studioDir}/budget/YYYY-MM-DD.json
 *
 * NOTE: cost numbers below are ROUGH estimates — tune COST_USD to the real
 * apiyi / 火山方舟 pricing. The guardrail's value is the mechanism (track + block
 * at the cap), not penny-accuracy. Budget is checked BEFORE firing and recorded
 * AFTER success, so failed calls don't count (minor: parallel submits can slightly
 * overshoot before the first records — acceptable for a soft daily cap).
 */
import fs from "node:fs";
import path from "node:path";
import { studioDir } from "./config";

const CAP_USD = Number(process.env.STUDIO_DAILY_BUDGET_USD ?? "100");

/** Rough USD per call — TUNE to real pricing. */
export const COST_USD: Record<string, number> = {
  generate_image: 0.04,
  edit_image: 0.04,
  text_to_video: 0.5,
  image_to_video: 0.5,
  veo_text_to_video: 0.8,
};

export function estimateCost(tool: string, params?: Record<string, unknown>): number {
  let base = COST_USD[tool] ?? 0.1;
  if ((tool === "text_to_video" || tool === "image_to_video") && params) {
    const dur = Number(params.duration ?? 5);
    base *= Math.max(1, dur / 5);
    if (params.resolution === "1080p") base *= 1.6;
    else if (params.resolution === "480p") base *= 0.6;
  }
  return Math.round(base * 1000) / 1000;
}

function todayKey(): string {
  return new Date().toISOString().slice(0, 10); // YYYY-MM-DD (UTC)
}
function budgetPath(day: string): string {
  return path.join(studioDir(), "budget", `${day}.json`);
}

export interface BudgetDay {
  date: string;
  capUsd: number;
  spentUsd: number;
  calls: Array<{ ts: string; tool: string; usd: number; source: string }>;
}

export function readBudget(day = todayKey()): BudgetDay {
  const p = budgetPath(day);
  if (!fs.existsSync(p)) return { date: day, capUsd: CAP_USD, spentUsd: 0, calls: [] };
  try {
    const j = JSON.parse(fs.readFileSync(p, "utf-8"));
    return { date: day, capUsd: CAP_USD, spentUsd: Number(j.spentUsd) || 0, calls: Array.isArray(j.calls) ? j.calls : [] };
  } catch {
    return { date: day, capUsd: CAP_USD, spentUsd: 0, calls: [] };
  }
}

export interface BudgetStatus {
  ok: boolean;
  capUsd: number;
  spentUsd: number;
  remainingUsd: number;
  estUsd: number;
  reason?: string;
}

/** Check whether one more `tool` call fits under today's cap. Does NOT mutate. */
export function checkBudget(tool: string, params?: Record<string, unknown>): BudgetStatus {
  const est = estimateCost(tool, params);
  const b = readBudget();
  const remaining = b.capUsd - b.spentUsd;
  const ok = est <= remaining;
  return {
    ok,
    capUsd: b.capUsd,
    spentUsd: b.spentUsd,
    remainingUsd: Math.max(0, remaining),
    estUsd: est,
    reason: ok
      ? undefined
      : `今日已用 $${b.spentUsd.toFixed(2)} / 上限 $${b.capUsd.toFixed(2)}，本次约 $${est.toFixed(2)} → 超额`,
  };
}

/** Record a successful spend for today. */
export function recordSpend(tool: string, usd: number, source = "ui"): void {
  const day = todayKey();
  const target = budgetPath(day);
  fs.mkdirSync(path.dirname(target), { recursive: true });
  const b = readBudget(day);
  b.spentUsd = Math.round((b.spentUsd + usd) * 1000) / 1000;
  b.calls.push({ ts: new Date().toISOString(), tool, usd, source });
  const tmp = target + ".tmp";
  fs.writeFileSync(tmp, JSON.stringify(b, null, 2), "utf-8");
  fs.renameSync(tmp, target);
}
