#!/usr/bin/env python3
"""obsidian-vault-audit-lite (MIT) — Zero-dependency broken [[wikilink]] & tag auditor for Obsidian vaults."""
from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
TAG_RE = re.compile(r"(?<!\w)#([A-Za-z0-9_-]+)")


def audit(vault_dir: Path) -> tuple[int, list[tuple[str, str]], dict[str, int]]:
    notes = sorted(vault_dir.rglob("*.md"))
    stems = {p.stem for p in notes}
    broken: list[tuple[str, str]] = []
    tags: Counter[str] = Counter()
    for p in notes:
        txt = p.read_text(encoding="utf-8")
        for m in WIKILINK_RE.finditer(txt):
            t = m.group(1).strip()
            if t not in stems:
                broken.append((p.name, t))
        for m in TAG_RE.finditer(txt):
            tags[m.group(1)] += 1
    return len(notes), broken, dict(tags.most_common(10))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit broken [[wikilinks]] and tags in a local Obsidian vault.")
    parser.add_argument("vault", help="Path to Obsidian vault folder")
    args = parser.parse_args(argv)
    n, broken, tags = audit(Path(args.vault))
    print(f"Scanned {n} notes | Broken wikilinks: {len(broken)} | Top tags: {tags}")
    for src, tgt in broken:
        print(f"  [BROKEN] {src} -> [[{tgt}]]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
