/**
 * Centralized env access for Poster Studio.
 *
 * Required:
 *   VAULT_ROOT    — absolute path to Obsidian vault (we read .claude/mcp.json from here)
 *   STUDIO_USER   — your folder name under 20_Members/ (gallery / pin-to-vault persists here)
 *
 * Optional:
 *   MCP_URL       — override
 *   MCP_AUTH      — override
 *
 * Resolution priority:
 *   1. Explicit env vars (MCP_URL / MCP_AUTH)
 *   2. Parse $VAULT_ROOT/.claude/mcp.json → mcpServers.vault-media
 *   3. Error
 *
 * Sibling-app awareness: this file is intentionally a structural sibling to
 * video-studio-web's lib/config.ts. We keep the same env-var names so users
 * can rsync both into ~/work/ without conflict (different STUDIO_USER per app
 * is *not* enforced — the per-app .poster-studio / .video-studio subdir keeps
 * them isolated).
 */

import fs from "node:fs";
import path from "node:path";

const VAULT_ROOT = process.env.VAULT_ROOT ?? "";
const RAW_STUDIO_USER = process.env.STUDIO_USER ?? "";

/**
 * SAFE_USER regex: only [A-Za-z0-9_-]{1,32}.
 * Anything else (slashes, dots, unicode) is rejected to guarantee paths
 * stay strictly within 20_Members/<validated_user>/...
 */
export const SAFE_USER = /^[A-Za-z0-9_-]{1,32}$/;
const STUDIO_USER = SAFE_USER.test(RAW_STUDIO_USER) ? RAW_STUDIO_USER : "";
if (RAW_STUDIO_USER && !STUDIO_USER) {
  // eslint-disable-next-line no-console
  console.error(
    `[poster-studio config] STUDIO_USER="${RAW_STUDIO_USER}" failed SAFE_USER ` +
      "regex; treating as unset to prevent path escape.",
  );
}

interface McpCreds {
  url: string;
  auth: string;
}

function loadFromVault(): McpCreds | null {
  if (!VAULT_ROOT) return null;
  const p = path.join(VAULT_ROOT, ".claude", "mcp.json");
  if (!fs.existsSync(p)) return null;
  try {
    const raw = fs.readFileSync(p, "utf-8");
    const j = JSON.parse(raw);
    const vm = j?.mcpServers?.["vault-media"];
    if (!vm) return null;
    const url = vm.url;
    const auth = vm.headers?.Authorization;
    if (typeof url !== "string" || typeof auth !== "string") return null;
    return { url, auth };
  } catch {
    return null;
  }
}

let _creds: McpCreds | null = null;

export function getMcpCreds(): McpCreds {
  if (_creds) return _creds;
  if (process.env.MCP_URL && process.env.MCP_AUTH) {
    _creds = { url: process.env.MCP_URL, auth: process.env.MCP_AUTH };
    return _creds;
  }
  const fromVault = loadFromVault();
  if (fromVault) {
    _creds = fromVault;
    return _creds;
  }
  throw new Error(
    "MCP creds not found. Set VAULT_ROOT in .env.local pointing to a vault " +
      "with .claude/mcp.json containing a 'vault-media' entry, OR set MCP_URL + MCP_AUTH directly.",
  );
}

export const config = {
  vaultRoot: VAULT_ROOT,
  studioUser: STUDIO_USER,
};

/** Per-user app state directory (gitignored runtime data). */
export function studioDir(): string {
  if (!VAULT_ROOT) {
    throw new Error("VAULT_ROOT not set — copy .env.local.example to .env.local.");
  }
  if (!STUDIO_USER) {
    // Fall back to a tmp dir; gallery will not survive but app still runs.
    return path.join(process.cwd(), ".poster-studio-fallback");
  }
  return path.join(VAULT_ROOT, "20_Members", STUDIO_USER, ".poster-studio");
}

/** Per-user attachments dir for the registration tables (图片URL.md / 视频URL.md). */
export function attachmentsDir(): string {
  if (!VAULT_ROOT || !STUDIO_USER) return "";
  return path.join(VAULT_ROOT, "20_Members", STUDIO_USER, "attachments");
}
