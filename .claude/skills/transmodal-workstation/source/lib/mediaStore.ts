/**
 * Client-side star/draft state for generated media, keyed by COS URL.
 *
 * status per url: "star" | "draft" | undefined(untouched)
 * Persisted to localStorage; shared across all MediaThumb / Lightbox instances
 * via useSyncExternalStore so toggling one card re-renders the rest.
 */
"use client";
import { useSyncExternalStore } from "react";

export type MediaStatus = "star" | "draft" | undefined;

const KEY = "transmodal.media.status.v1";
let statuses: Record<string, "star" | "draft"> = {};
let loaded = false;
const listeners = new Set<() => void>();

function load() {
  if (loaded) return;
  loaded = true;
  try {
    statuses = JSON.parse(localStorage.getItem(KEY) || "{}");
  } catch {
    statuses = {};
  }
}
function persist() {
  try {
    localStorage.setItem(KEY, JSON.stringify(statuses));
  } catch {}
}
function emit() {
  listeners.forEach((l) => l());
}

export function subscribe(cb: () => void) {
  listeners.add(cb);
  return () => {
    listeners.delete(cb);
  };
}
export function snapshot(): Record<string, "star" | "draft"> {
  load();
  return statuses;
}
export function getStatus(url: string): MediaStatus {
  load();
  return statuses[url];
}
/** Local-only state update (replaces the map object so subscribers re-render). */
export function setStatusLocal(url: string, s: "star" | "draft") {
  load();
  statuses = { ...statuses, [url]: s };
  persist();
  emit();
}

const EMPTY: Record<string, "star" | "draft"> = {};

/** Reactive read of a single url's status. */
export function useMediaStatus(url: string): MediaStatus {
  const map = useSyncExternalStore(
    subscribe,
    snapshot,
    () => EMPTY, // SSR snapshot
  );
  return map[url];
}

/**
 * Persist a status change to the vault via the backend, with optimistic local
 * update + rollback on failure.
 */
export async function persistStatus(
  item: { url: string; kind: "image" | "video"; alt?: string },
  starred: boolean,
) {
  const prev = getStatus(item.url);
  setStatusLocal(item.url, starred ? "star" : "draft");
  try {
    const res = await fetch("/api/media/star", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        url: item.url,
        kind: item.kind,
        starred,
        desc: item.alt ?? "",
      }),
    });
    if (!res.ok) {
      const d = await res.json().catch(() => ({}));
      throw new Error(d.error || `HTTP ${res.status}`);
    }
  } catch (e) {
    // rollback
    if (prev) setStatusLocal(item.url, prev);
    else {
      load();
      const { [item.url]: _drop, ...rest } = statuses;
      statuses = rest;
      persist();
      emit();
    }
    console.error("media star failed:", e);
    if (typeof window !== "undefined") {
      window.dispatchEvent(
        new CustomEvent("media-star-error", { detail: (e as Error).message }),
      );
    }
  }
}
