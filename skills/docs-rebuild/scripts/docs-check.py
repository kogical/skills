#!/usr/bin/env python3
"""Check docs/ against the rules in docs/WRITING.md: the metadata line, relative links, the
README index, and (as warnings) docs whose covered paths changed after their "Verified" date. Standard library only.

Usage: python3 docs-check.py [REPO_ROOT]   (default: the git repo containing the current directory)

Copy this file into the repo (for example scripts/docs-check.py) and run it from the repo's lint
or CI task."""
import re
import subprocess
import sys
from pathlib import Path

META = re.compile(r'^Verified: (\d{4}-\d{2}-\d{2})(?: · Covers: (.+))?$')


def repo_root() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).resolve()
    out = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True)
    return Path(out.stdout.strip()) if out.returncode == 0 else Path.cwd()


ROOT = repo_root()
DOCS = ROOT / 'docs'
errors: list[str] = []
warnings: list[str] = []


def last_commit_date(path: str) -> str:
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', path], cwd=ROOT, capture_output=True, text=True)
    return out.stdout.strip()


if not (DOCS / 'README.md').is_file():
    sys.exit(f'docs-check: {DOCS.relative_to(ROOT) if DOCS.is_relative_to(ROOT) else DOCS}/README.md not found')

files = sorted(p for p in DOCS.rglob('*') if p.is_file())
for p in files:
    if p.suffix != '.md':
        errors.append(f'{p.relative_to(ROOT)}: only Markdown belongs in docs/')
files = [p for p in files if p.suffix == '.md']
readme = (DOCS / 'README.md').read_text()

for file in files:
    rel = file.relative_to(ROOT)
    text = file.read_text()
    lines = text.rstrip('\n').split('\n')

    # Header: "# Title", blank, metadata line.
    meta = META.match(lines[2]) if len(lines) > 2 and lines[0].startswith('# ') else None
    if not meta:
        errors.append(f'{rel}: must start with "# Title", a blank line, then "Verified: YYYY-MM-DD[ · Covers: ...]"')
    else:
        verified, covers = meta.group(1), re.findall(r'`([^`]+)`', meta.group(2) or '')
        for path in covers:
            if not (ROOT / path).exists():
                errors.append(f'{rel}: covered path `{path}` does not exist')
                continue
            changed = last_commit_date(path)
            if changed and changed > verified:
                warnings.append(f'{rel}: `{path}` changed on {changed}, after the doc was verified ({verified})')

    # Relative links must resolve (anchors and external links are not checked).
    for target in re.findall(r'\]\(([^)\s]+)\)', text):
        path = target.split('#')[0]
        if path and not re.match(r'^[a-z]+:', path, re.I) and not (file.parent / path).exists():
            errors.append(f'{rel}: broken link {target}')

    # Every doc is reachable from the index.
    from_readme = file.relative_to(DOCS).as_posix()
    if from_readme != 'README.md' and f'({from_readme})' not in readme:
        errors.append(f'{rel}: not linked from docs/README.md')

for w in warnings:
    print(f'warning: {w}', file=sys.stderr)
for e in errors:
    print(f'error: {e}', file=sys.stderr)
print(
    f'docs-check: {len(files)} files, {len(errors)} errors, {len(warnings)} stale warnings'
)
sys.exit(1 if errors else 0)
