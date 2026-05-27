# Upstream Tracking — music-composition

This skill is a **snapshot import** from upstream, not a git subtree.

## Local modifications (post-import)

Changes made in this vault that diverge from upstream — **must be re-applied or reviewed when syncing future upstream releases**:

| Date | File | Change | Reason |
|---|---|---|---|
| 2026-05-27 | `SKILL.md` frontmatter `description` | Expanded to include lyric / vocal / topline / vocal direction / prosody triggers + Chinese 触发词("写一首歌" / "歌词" / "演唱指导" / "换气" 等). Original kept the music-theory framing only; the existing `references/songwriting/*` content (44K) was dead weight without these triggers. | Skill team-vault feedback (marx): "writes only instrumentals, no vocals". See `20_Members/marx/Drafts/lyric-vocal-upgrade-proposal.md`. |

## Source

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
