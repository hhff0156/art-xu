/**
 * Centralized env access for Video Studio.
 *
 * Required:
 *   VAULT_ROOT   — absolute path to Obsidian vault (we read .claude/mcp.json from here)
 *   STUDIO_USER  — your folder name under 20_Members/ (where gallery/characters persist)
 *
 * Optional:
 *   MCP_URL      — override (defaults to reading from $VAULT_ROOT/.claude/mcp.json)
 *   MCP_AUTH     — override (defaults to reading from $VAULT_ROOT/.claude/mcp.json)
 *
 * Resolution priority:
 *   1. Explicit env vars (MCP_URL / MCP_AUTH)
 *   2. Parse $VAULT_ROOT/.claude/mcp.json -> mcpServers.vault-media
 *   3. Error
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
    `[video-studio config] STUDIO_USER="${RAW_STUDIO_USER}" failed SAFE_USER ` +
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

export function studioDir(): string {
  if (!VAULT_ROOT) {
    throw new Error("VAULT_ROOT not set — copy .env.local.example to .env.local.");
  }
  if (!STUDIO_USER) {
    // Fall back to a tmp dir; gallery/characters will not survive but app still runs.
    return path.join(process.cwd(), ".video-studio-fallback");
  }
  return path.join(VAULT_ROOT, "20_Members", STUDIO_USER, ".video-studio");
}

export function attachmentsDir(): string {
  if (!VAULT_ROOT || !STUDIO_USER) return "";
  return path.join(VAULT_ROOT, "20_Members", STUDIO_USER, "attachments");
}
