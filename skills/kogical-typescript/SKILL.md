---
name: kogical-typescript
description: >-
  Kogical's opinionated TypeScript stack: Bun as the runtime, package manager,
  linter (bun lint), formatter (bun fmt), type checker (bun check), test runner
  and AOT compiler (bun compile), Bun's built-in APIs over npm packages, and
  strict TypeScript with no any. Use for any TypeScript work in a Kogical repo,
  when starting a new TypeScript project, when migrating a TypeScript project to
  Bun, or whenever the user points at this skill in any other repo. TypeScript
  only, not JavaScript.
license: MIT
compatibility: >-
  Needs Bun 1.5 or newer and a terminal with internet access to check for
  newer Bun releases.
metadata:
  author: kogical
  version: "1.0.0"
---

# Kogical TypeScript

This skill is opinionated. It's the TypeScript stack Kogical uses in its own repos, written down so a prompt can say "use kogical-typescript" instead of listing the stack every time. If the user points you at it in a repo that has nothing to do with Kogical, they chose this stack on purpose: apply it the same way.

The short version: **Bun for everything it can do, strict TypeScript, no `any`.**

It covers TypeScript only. If it was loaded in a plain JavaScript codebase, that was a mistake; ignore it.

## Ground rules

- The user's request wins over this skill. Never install, remove, migrate or upgrade anything without asking first. Propose the change, then wait.
- In a project that already uses this stack, follow the project's own config (`tsconfig.json`, `bunfig.toml`) where it differs from the defaults below.
- Prefer a Bun built-in over an npm package, and a Bun command over a separate tool, wherever Bun covers the job.

## Check the Bun version first

This skill was written against Bun 1.5.0 (December 2026). Bun ships fast, so before relying on it:

1. Run `bun --version`.
2. If it's older than 1.5, ask the user before running `bun upgrade`. Most of this skill needs 1.5.
3. Check [bun.com/blog](https://bun.com/blog) for releases newer than 1.5. If there are any, read their notes: where they differ from this skill, the newer notes win. `bun <command> --help` on the installed version is the final word on flags.

## Use this instead

| Instead of | Use |
| :--- | :--- |
| Node.js, `ts-node`, `tsx` | `bun run file.ts`, or `bun file.ts` |
| `nodemon` | `bun --watch file.ts` |
| npm, pnpm, yarn | `bun install`, `bun add`, `bun remove`, `bun update` |
| `npx`, `pnpm dlx` | `bunx` (or `bun x`) |
| ESLint, oxlint, typescript-eslint | `bun lint` |
| Prettier, oxfmt | `bun fmt` |
| `tsc --noEmit`, tsgo | `bun check` |
| Vitest, Jest | `bun test` (Vitest-style files run without installing `vitest`) |
| esbuild, tsup, Rollup, webpack | `bun build`, `bun build --library` for a package to publish |
| `tsc` for `.d.ts` files | `bun build --dts` |
| pkg, `node --experimental-sea`, nexe | `bun compile` (see [AOT](#aot-compilation-with-bun-compile)) |
| husky + lint-staged | `bun lint --staged --fix && bun fmt --staged` in a pre-commit hook |
| `dotenv` | nothing: Bun loads `.env` files by itself |
| Express, Fastify, Koa, `ws` | `Bun.serve()` (routes, WebSockets, HTTP/2) |
| `pg`, `postgres`, `mysql2` | `Bun.SQL` / `sql` from `"bun"` |
| `better-sqlite3`, `sqlite3` | `bun:sqlite` |
| `ioredis`, `redis` | `Bun.redis` / `RedisClient` from `"bun"` |
| `@aws-sdk/client-s3` (for plain object storage) | `Bun.s3` / `S3Client` from `"bun"` |
| `bcrypt`, `argon2` | `Bun.password` |
| `execa`, `zx`, `shelljs` | `Bun.$` |
| `glob`, `fast-glob` | `Bun.Glob` |
| `fs-extra`, `fs.readFile` for whole files | `Bun.file()`, `Bun.write()` |
| `uuid` | `crypto.randomUUID()`, `Bun.randomUUIDv7()` |
| `node-fetch`, `axios` | the global `fetch` |
| `@types/node` | `@types/bun` (includes Node's types) |

If Bun has no equivalent, an npm package is fine. Pick a maintained, ESM, typed one.

## Writing TypeScript

- **Strict everywhere.** Use the tsconfig under [New projects](#new-projects). Don't loosen a flag to make an error go away; fix the code.
- **ES modules only.** Use `import` and `export`, never `require()` or `module.exports`. Use `await import()` for code that should load later. Use `import type` for type-only imports (`verbatimModuleSyntax` enforces it).
- **No `any`.** Use `unknown` and narrow it, a generic, or a real type. Validate data from outside the program (requests, files, env) at the boundary, so everything past it has real types.
- **Casts are a last resort.** When the types can't express something true (an untyped or wrongly typed library, say), cast once at the boundary with `as unknown as T` and never let the unsafe value spread. A literal `any` is only for the rare case `unknown` can't work, such as a generic constraint an untyped library forces on you.
- **Tag every cast.** Every `as unknown as T` and every `any` gets a comment directly above it, tagged so `UNSAFE-CAST` finds them all. The scope is the library or module at fault. Say why it can't be typed, and what would let you remove it:

  ```ts
  // UNSAFE-CAST(legacy-sdk): the SDK types the payload as {}, but it is always a Session.
  // Remove once legacy-sdk ships real types (tracked upstream).
  const session = payload as unknown as Session;
  ```

  A literal `any` also needs the lint rule turned off for that line, under the same comment:

  ```ts
  // UNSAFE-CAST(untyped-plugin): register() rejects unknown in its generic constraint.
  // eslint-disable-next-line typescript/no-explicit-any
  plugin.register<any>(handler);
  ```

- **Run the checks before you call it done:** `bun check`, `bun lint`, `bun fmt --check` and `bun test`.

## New projects

Ask the user before scaffolding, then:

1. `bun init -y` (or `bun init -y <folder>`). It writes `package.json`, `tsconfig.json`, `index.ts`, `.gitignore` and a generic `CLAUDE.md`.
2. Delete that generic `CLAUDE.md`: this skill replaces it. Write a short `AGENTS.md` for the project instead, and apply the `kogical-structure` skill if it's installed.
3. In `tsconfig.json`, keep what `bun init` wrote (it already sets `strict`, `noUncheckedIndexedAccess`, `noImplicitOverride` and `verbatimModuleSyntax`), then change:

   ```jsonc
   "allowJs": false,
   "exactOptionalPropertyTypes": true,
   "noUnusedLocals": true,
   "noUnusedParameters": true
   ```

4. Set up lint and format in `bunfig.toml`. Formatting uses Prettier's defaults, so `[fmt]` stays empty:

   ```toml
   [lint]
   typeAware = true

   [lint.rules]
   "typescript/no-explicit-any" = "error"
   "typescript/no-floating-promises" = "error"
   "typescript/no-require-imports" = "error"
   "typescript/consistent-type-imports" = "error"

   [fmt]
   ```

5. Set the scripts in `package.json` (`bun init` adds a `typecheck` script; replace it):

   ```json
   "scripts": {
     "check": "bun check",
     "lint": "bun lint",
     "fmt": "bun fmt",
     "test": "bun test"
   }
   ```

   Drop the `typescript` peer dependency `bun init` adds: `bun check` doesn't need it. Pin `@types/bun` to the installed Bun version instead of `latest`.

6. Add CI, for example `.github/workflows/ci.yml`:

   ```yaml
   name: CI
   on: [push, pull_request]
   jobs:
     check:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: oven-sh/setup-bun@v2
           with:
             bun-version-file: package.json
         - run: bun install --frozen-lockfile
         - run: bun check
         - run: bun lint
         - run: bun fmt --check
         - run: bun test
   ```

   For `bun-version-file` to work, set `"packageManager": "bun@<version>"` in `package.json`; otherwise use `bun-version: latest`.

7. Run all four checks once, and fix anything they report.

Repo scripts (release, codegen, one-off tasks) go in `scripts/ts/` and run with `bun`, called from just recipes. `kogical-structure` describes that layout.

Don't add git hooks unless the user asks. If they do, the pre-commit command is `bun lint --staged --fix && bun fmt --staged`.

## Migrating an existing project

The skill moves projects onto Bun, but only with the user's go-ahead:

1. **Survey.** Find what the project uses now: package manager and lockfile, runtime, linter, formatter, type checker, test runner, bundler, and npm packages from the replacement table. Run `bun lint --doctor` and `bun fmt --doctor`: they show which rules and files Bun handles natively and which packages could go.
2. **Propose a plan**, as a table: current tool, Bun replacement, packages to remove, known gaps (`bun lint` runs JavaScript plugin rules as JavaScript, and `bun test` doesn't read `vitest.config.ts`).
3. **Wait for approval** of the whole plan. The user may approve only part of it.
4. **One tool per commit.** Swap one tool, remove its packages and config, update the scripts and CI, then run every check. Commit, then move to the next tool.
5. **Stop and ask** when the output changes: new lint errors, files `bun fmt` would reformat, type errors `tsc` didn't report, or tests that fail under `bun test`. Don't bulk-fix or reformat the whole codebase without a yes.

Once the toolchain is done, offer to bring the tsconfig and lint rules up to the [new-project](#new-projects) defaults, and to replace npm packages with Bun built-ins. Ask for each one separately.

## AOT compilation with `bun compile`

`bun compile` is not a bundler. It compiles TypeScript, and the npm packages it imports, ahead of time into **machine code**, using the types to generate it. The output is a standalone executable. It's short for `bun build --compile --aot`. `bun build --compile` without `--aot` is the old way: it bundles the JavaScript into a copy of the Bun runtime.

Whether a project should use it depends on the project, and it's the user's call. Mention it when it fits: CLIs and tools shipped as one binary, fast startup, servers deployed as one file. Don't switch a project to it without being asked. In Bun 1.5.0, `bun compile --help` marks it **experimental**.

In a project that already uses AOT (a `package.json` script or CI step runs `bun compile` or `--aot`):

- After changing code, run `bun check --aot --explain <entry>`. It lists code that compiles to a slow path, worst first, with how to fix it, without building the binary. Fix what's fixable; leave the rest and say why.
- Type errors fail the build, so keep `bun check` clean.
- Test the built executable itself, not just `bun run`: AOT builds behave differently (no `.env` autoload by default, no code loaded from disk, files need `--asset`).

The flags, caveats and sizes are in [references/bun-1.5.md](references/bun-1.5.md).

## Reference

[references/bun-1.5.md](references/bun-1.5.md) lists what Bun 1.5 added and changed: `bun lint`, `bun fmt`, `bun check`, `bun compile`, the test runner and bundler changes, and the breaking changes to watch for when upgrading.
