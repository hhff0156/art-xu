/**
 * In-memory task store.
 *
 * Because vault-media MCP is synchronous (the HTTP call blocks for 30-180s),
 * we wrap it with a task model: client gets task_id immediately, polls for
 * status. If the Next.js process restarts, in-flight tasks are lost.
 *
 * Persistence: completed tasks are appended to gallery.jsonl in vault.ts.
 * The in-memory map only holds in-flight + recently-completed tasks (last 200).
 */

import { randomUUID } from "node:crypto";

export type TaskKind = "image" | "video";
export type TaskStatus = "queued" | "running" | "done" | "error" | "aborted";

export interface TaskRecord {
  id: string;
  kind: TaskKind;
  tool: string;
  prompt: string;
  params: Record<string, unknown>;
  status: TaskStatus;
  startedAt: number;
  completedAt?: number;
  url?: string;
  poster?: string;        // for image_to_video: the source image URL
  rawResult?: string;     // full text from MCP (for debugging)
  error?: string;
  characters?: string[];  // character card IDs referenced
  abortController?: AbortController;
}

const tasks = new Map<string, TaskRecord>();
const MAX_TASKS = 200;

export function createTask(init: Omit<TaskRecord, "id" | "status" | "startedAt">): TaskRecord {
  const id = `gen_${randomUUID().slice(0, 8)}`;
  const rec: TaskRecord = {
    ...init,
    id,
    status: "queued",
    startedAt: Date.now(),
    abortController: new AbortController(),
  };
  tasks.set(id, rec);
  // Trim old tasks if we exceed cap
  if (tasks.size > MAX_TASKS) {
    const oldest = [...tasks.values()].sort((a, b) => a.startedAt - b.startedAt)[0];
    if (oldest) tasks.delete(oldest.id);
  }
  return rec;
}

export function getTask(id: string): TaskRecord | undefined {
  return tasks.get(id);
}

export function updateTask(id: string, patch: Partial<TaskRecord>): TaskRecord | undefined {
  const t = tasks.get(id);
  if (!t) return undefined;
  Object.assign(t, patch);
  return t;
}

export function abortTask(id: string): boolean {
  const t = tasks.get(id);
  if (!t) return false;
  t.abortController?.abort();
  t.status = "aborted";
  t.completedAt = Date.now();
  return true;
}

export function listTasks(): TaskRecord[] {
  return [...tasks.values()].sort((a, b) => b.startedAt - a.startedAt);
}

/** Mean elapsed seconds across recent successful tasks of a given tool, for ETA display. */
export function meanElapsedS(tool: string): number | null {
  const done = [...tasks.values()].filter(
    (t) => t.tool === tool && t.status === "done" && t.completedAt,
  );
  if (done.length === 0) return null;
  const total = done.reduce((sum, t) => sum + ((t.completedAt ?? 0) - t.startedAt), 0);
  return Math.round(total / done.length / 1000);
}
