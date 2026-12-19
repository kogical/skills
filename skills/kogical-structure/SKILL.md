---
name: kogical-structure
description: >-
  Kogical's opinionated repo layout for agents and scripts: AGENTS.md as the
  one instructions file with CLAUDE.md linked to it, .agents/skills as the one
  skills folder with .claude/skills linked to it, a root justfile that imports
  recipes from scripts/just/, TypeScript scripts in scripts/ts/, and which
  skills to suggest installing. Use when setting up a new Kogical repo, when a
  repo is missing these links or folders, when adding a task runner or repo
  scripts, or whenever the user points at this skill in any other repo.
license: MIT
compatibility: >-
  Needs git and a filesystem with symlinks (Windows needs Developer Mode or
  core.symlinks; there's a fallback below). The justfile parts need just.
metadata:
  author: kogical
  version: "0.1.0"
---

# Kogical repo structure

This skill is opinionated: it's how Kogical lays out its own repos, so every agent and every person finds things in the same place. If the user points you at it in a repo that has nothing to do with Kogical, apply it the same way.

It's deliberately small for now. Never create, move, link or install anything without asking the user first. Show what you'd change, then wait.

## One instructions file, one skills folder

Agents look for instructions and skills in different places. Keep one real copy of each and link the rest to it:

| Real | Link | Why |
| :--- | :--- | :--- |
| `AGENTS.md` | `CLAUDE.md` → `AGENTS.md` | Claude Code reads `CLAUDE.md`; most other agents read `AGENTS.md`. |
| `.agents/skills/` | `.claude/skills` → `../.agents/skills` | `npx skills add` installs into `.agents/skills/`; Claude Code reads `.claude/skills/`. |

From the repo root:

```bash
ln -s AGENTS.md CLAUDE.md
mkdir -p .agents/skills .claude
ln -s ../.agents/skills .claude/skills
```

Commit the links themselves (git stores them as symlinks). Check with `git ls-files -s CLAUDE.md .claude/skills`: both should show mode `120000`.

**No symlinks?** On Windows without Developer Mode, or a clone with `core.symlinks=false`, a link becomes a text file holding its target path. In that case make `CLAUDE.md` a real file whose only line is `@AGENTS.md` (Claude Code reads the import), and tell the user `.claude/skills` needs symlink support.

**Files already there.** If the repo already has a real `CLAUDE.md`, or a real `.claude/skills/` with skills in it, don't overwrite either. Show the user what's there and propose a merge: the `CLAUDE.md` content goes into `AGENTS.md`, the skills move to `.agents/skills/`. Replace them with links only after the user approves.

## Scripts and the justfile

Repo tasks go through [just](https://just.systems). The layout:

```text
justfile            # imports the files in scripts/just/, plus a default recipe
scripts/
  just/             # recipes, grouped by topic: one .just file each
    ts.just
    release.just
  ts/               # scripts too big for a recipe, in TypeScript, run with bun
    bump-version.ts
```

- **Recipes** live in `scripts/just/<topic>.just`, not in the root `justfile`.
- **The root `justfile`** only imports them, one line per file (just has no wildcard imports), and lists recipes by default:

  ```just
  import 'scripts/just/ts.just'
  import 'scripts/just/release.just'

  default:
      @just --list
  ```

  When you add a file to `scripts/just/`, add its `import` line too.

- **Recipes run from the repo root**, even when imported, so paths in them are relative to the root.
- **Anything more than a few shell lines** becomes a TypeScript script in `scripts/ts/`, and the recipe just calls it:

  ```just
  # Bump the version in package.json and tag it
  bump version:
      bun scripts/ts/bump-version.ts {{version}}
  ```

  Write those scripts the way `kogical-typescript` says if it's installed: strict TypeScript, run with Bun, `Bun.$` for shell commands.

- Give each recipe a `#` comment on the line above it. just shows it in `just --list`.

## Skills to suggest

When setting a repo up, or when it's clearly missing one, suggest skills that fit. Give the exact command, and install only after the user says yes:

| Repo | Suggest | Command |
| :--- | :--- | :--- |
| Roblox game | the `roblox-*` skills (`npx skills add kogical/skills --list` shows them) | `npx skills add kogical/skills --skill roblox-development roblox-modern-luau ...` |
| TypeScript project | `kogical-typescript` | `npx skills add kogical/skills --skill kogical-typescript` |
| Any repo | `docs-rebuild`, `docs-upkeep` | `npx skills add kogical/skills --skill docs-rebuild docs-upkeep` |
| Any repo | `grill-me` and `grilling` (not Kogical's, but very useful for stress-testing a plan) | `npx skills add mattpocock/skills --skill grill-me grilling` |

`grill-me` only calls `grilling`, so install both. Skills from anywhere else: mention them only when the repo clearly needs something these don't cover.
