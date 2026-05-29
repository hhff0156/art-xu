/**
 * Client-side conversation navigation shared by the Sidebar and ChatView.
 *
 * Switching conversations used to do a full `window.location.reload()` on
 * hashchange. That reloads the whole app (sidebar + chat) and flashes. Instead
 * we drive it with history.pushState + a custom event so ChatView can swap its
 * per-conv state in place — no reload.
 *
 * pushState fires NEITHER hashchange NOR popstate, so we dispatch CONV_EVENT
 * ourselves; both ChatView and the Sidebar listen for it (plus popstate /
 * hashchange for browser back-forward and manual hash edits).
 *
 * No node imports here — safe to import from "use client" components.
 */
export const CONV_EVENT = "transmodal:conv";

/** Parse `#conv=<id>` out of the current URL hash. */
export function readConvFromHash(): string | null {
  if (typeof window === "undefined") return null;
  const m = window.location.hash.match(/conv=([\w-]+)/);
  return m ? m[1] : null;
}

/**
 * Switch the hub to a conversation.
 *   - On the hub home ("/"): smooth — pushState + CONV_EVENT (no reload).
 *   - From a skill route ("/s/…"): full navigation to "/" with that conv,
 *     because the home view isn't mounted there.
 */
export function navigateConv(id: string): void {
  if (typeof window === "undefined") return;
  const url = `/#conv=${id}`;
  if (window.location.pathname !== "/") {
    window.location.href = url; // cross-route: real navigation to the hub
    return;
  }
  history.pushState(null, "", url);
  window.dispatchEvent(new CustomEvent<string>(CONV_EVENT, { detail: id }));
}
