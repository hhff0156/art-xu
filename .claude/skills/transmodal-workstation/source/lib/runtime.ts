/**
 * Per-host runtime directory resolution.
 *
 * Everything that is host-local, not-for-git "runtime state" of this
 * workstation lives under one folder in the vault:
 *
 *   {VAULT_ROOT}/20_Members/{WORKSTATION_USER}/.workstation/
 *     ├── convs/                 # one .md per conversation (see api/chat/persist)
 *     └── workstations.json      # the left-rail launcher list (see lib/workstations)
 *
 * `.workstation/` is gitignored, so this never pollutes the team repo, and it
 * sits OUTSIDE the Next.js project tree — writing to it never trips the dev
 * file-watcher into a reload.
 */
import path from "node:path";
import { config } from "./config";

// Same constraint api/chat/persist puts on the user folder name: alphanumerics
// + dash/underscore + dot (for usernames like `marx.zhao`). No slashes / `..`.
const SAFE_USER = /^[\w.-]{1,64}$/;

export function workstationUser(): string {
  const user = (process.env.WORKSTATION_USER || "").trim();
  if (!user) {
    throw new Error(
      "WORKSTATION_USER not set — add it to .env.local (e.g. WORKSTATION_USER=marx).",
    );
  }
  if (!SAFE_USER.test(user)) {
    throw new Error("invalid WORKSTATION_USER");
  }
  return user;
}

/** Absolute path to `{VAULT_ROOT}/20_Members/{user}/.workstation`. */
export function runtimeDir(): string {
  return path.join(config.vaultRoot, "20_Members", workstationUser(), ".workstation");
}
