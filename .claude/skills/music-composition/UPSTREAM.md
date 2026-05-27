# Upstream Tracking — music-composition

This skill is a **snapshot import** from upstream, not a git subtree.

## Source

- **Upstream repo**: https://github.com/SJY051/music-composition
- **Imported at commit**: `07cecf9c8fd15249ea3da311dc9a7c7893ff801f`
- **Imported on**: 2026-05-27
- **Imported by**: marx (Obsidian Vault `.claude/skills/` team-shared batch)

## Attribution (CC BY 4.0 requirement)

Based on "Music Composition Agent Skill v1.0" by SJY051 and contributors,
licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

Code under `scripts/` is licensed under MIT.

## What was kept

- `SKILL.md`, `README.md`, `LICENSE.md`, `KNOWN-LIMITATIONS.md`
- `references/` (full directory — ~1.3M, loaded on-demand by Claude Code)
- `assets/` (full directory — 156K cheatsheets)
- `scripts/music_theory_sanity_check.py` (cross-platform Python stdlib only)

## What was dropped (maintainer-only, not needed at runtime)

- `MAINTENANCE.md`, `RELEASE-NOTES-*.md`, `VALIDATION-*.md`,
  `RELEASE-ROADMAP.md`, `RC1-*-decision-memo-*.md`
- `README.ko.md` (Korean version, team has no Korean speakers)
- `benchmarks/` (maintainer-only)
- `.gitignore` (repo-level, not needed inside vault)

## Updating from upstream

This is a one-time snapshot. To pull upstream updates later:

1. `git clone --depth 1 https://github.com/SJY051/music-composition.git /tmp/mc-new`
2. `diff -r .claude/skills/music-composition/ /tmp/mc-new/ | less`
3. Manually merge relevant changes (skip the dropped files above)
4. Update the `Imported at commit` line above to the new SHA
5. Commit with a message like `chore(skills): sync music-composition to upstream <new-sha>`

## Cross-platform compliance (CLAUDE.md §5.x)

Verified at import time:
- Scripts only use Python stdlib (`os`, `re`, `sys`, `pathlib`)
- No `subprocess`, `sips`, `pbcopy`, `osascript`, `afplay`, or other macOS-only commands
- No hardcoded paths

## Related vault docs

- Shortlist evaluation: `20_Members/marx/Drafts/songwriting-skills-shortlist.md`
- Integration proposal: `20_Members/marx/Drafts/songwriting-skill-integration-proposal.md`
