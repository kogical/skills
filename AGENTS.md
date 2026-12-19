# AGENTS.md

This repo publishes [Agent Skills](https://agentskills.io) that people install with `bunx skills add kogical/skills`. Each skill is a folder in `skills/`.

- Keep this file minimal: only what nearly every agent working here needs. The rules for writing and checking skills are in `CONTRIBUTING.md`; follow them for every skill you touch.
- Roblox skills are named `roblox-<topic>`. Kogical's opinionated house-style skills, usable in any repo that opts in, are named `kogical-<topic>`. Other skills that work in any repo get a plain name (`docs-rebuild`, `docs-upkeep`).
- Adding, renaming or removing a skill: update the README's skill table, the dropdown in `.github/ISSUE_TEMPLATE/wrong-guidance.yml`, then run `bunx skills add . --list` to confirm the CLI finds it.
- A skill must stand alone once installed: it can name other skills, but must not link to files outside its own folder.
- `README.md` is user-facing. Load the `copywriting` skill (`.agents/skills/copywriting/`) before changing its wording; pure link or path fixes don't need it.
- `.agents/skills/` holds skills used to work on this repo (pinned in `skills-lock.json`), not published ones. Don't edit them by hand.
- Brand assets and their rules are in `docs/branding/` (see its `README.md`). All text in the SVGs is outlined, so changing a word means re-outlining it.
- Commit messages: conventional commits (`feat:`, `fix:`, `docs:`, `chore:`).
