#!/usr/bin/env python3
"""Check a decision map: card fields, references, and agreement with the index tree.

Usage: check_map.py <index.md> <cards.md or directory>...
Exits 1 when any problem is found.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

CARD = re.compile(
    r"^#{2,3} (DP-\d+) · .+\n\n"
    r"Level (\d+) · Parent: (\S+) · Also depends on: (.*)\n\n"
    r"Stakes: (\S+) · Status: (\S+)",
    re.M,
)
HEADING = re.compile(r"^#{2,3} (DP-\d+) · ", re.M)
TREE = re.compile(r"^( *)- (DP-\d+) \[(\d+)\]", re.M)
STATUSES = {"open", "decided", "deferred", "waiting", "dropped"}


def read_cards(paths: list[Path], problems: list[str]) -> dict[str, dict]:
    cards: dict[str, dict] = {}
    files = [f for p in paths for f in (sorted(p.glob("*.md")) if p.is_dir() else [p])]
    for file in files:
        text = file.read_text(encoding="utf-8")
        parsed = {m[1] for m in CARD.finditer(text)}
        for card_id in HEADING.findall(text):
            if card_id not in parsed:
                problems.append(
                    f"{card_id}: field lines missing or malformed ({file.name})"
                )
        for m in CARD.finditer(text):
            if m[1] in cards:
                problems.append(f"{m[1]}: duplicate ID")
            cards[m[1]] = {
                "level": int(m[2]),
                "parent": m[3],
                "deps": re.findall(r"DP-\d+", m[4]),
                "stakes": m[5],
                "status": m[6],
            }
    return cards


def read_tree(index: Path) -> dict[str, tuple[int, str]]:
    tree: dict[str, tuple[int, str]] = {}
    stack: list[str] = []
    for m in TREE.finditer(index.read_text(encoding="utf-8")):
        depth = len(m[1]) // 2
        stack = stack[:depth]
        tree[m[2]] = (int(m[3]), stack[-1] if stack else "none")
        stack.append(m[2])
    return tree


def check(index: Path, card_paths: list[Path]) -> list[str]:
    problems: list[str] = []
    cards = read_cards(card_paths, problems)
    tree = read_tree(index)
    for card_id, card in sorted(cards.items()):
        parent = card["parent"]
        if parent != "none":
            if parent not in cards:
                problems.append(f"{card_id}: parent {parent} does not exist")
            elif cards[parent]["level"] > card["level"]:
                problems.append(f"{card_id}: parent {parent} is at a lower level")
        for dep in card["deps"]:
            if dep not in cards:
                problems.append(f"{card_id}: depends on {dep}, which does not exist")
        if card["stakes"] not in {"high", "low"}:
            problems.append(f"{card_id}: stakes '{card['stakes']}' is not high or low")
        if card["status"] not in STATUSES:
            problems.append(f"{card_id}: status '{card['status']}' is not recognized")
        if card_id not in tree:
            problems.append(f"{card_id}: missing from the index tree")
        elif tree[card_id] != (card["level"], parent):
            problems.append(f"{card_id}: index tree shows level/parent {tree[card_id]}")
    for card_id in sorted(set(tree) - set(cards)):
        problems.append(f"{card_id}: in the index tree but has no card")
    return problems


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    problems = check(Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]])
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
