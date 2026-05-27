/**
 * Centralized env access.
 *
 * The dashboard only needs to know two things:
 *   - VAULT_ROOT  — absolute path to your Obsidian vault (required)
 *   - CLAUDE_BIN  — path to the `claude` CLI binary (defaults to "claude" on PATH)
 *
 * Everything else (Claude Code OAuth, vault-media MCP, model selection, etc.)
 * is handled by the claude CLI itself, which we spawn per request.
 */
export const config = {
  vaultRoot: process.env.VAULT_ROOT ?? "",
};

export function assertVaultRoot() {
  if (!config.vaultRoot) {
    throw new Error(
      "VAULT_ROOT not set — copy .env.local.example to .env.local and fill in the absolute path to your Obsidian vault.",
    );
  }
}
