#!/usr/bin/env python3
from pathlib import Path
import argparse


BASE = Path(__file__).resolve().parents[1]
SEARCH_DIRS = ["wiki", "inspiration", "outputs"]


def iter_files():
    for directory in SEARCH_DIRS:
        root = BASE / directory
        if not root.exists():
            continue
        for file in root.rglob("*.md"):
            if not file.name.startswith("."):
                yield file


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    args = parser.parse_args()
    query = args.query.lower()

    for file in iter_files():
        text = file.read_text(encoding="utf-8", errors="ignore")
        matches = [
            (idx, line.strip())
            for idx, line in enumerate(text.splitlines(), start=1)
            if query in line.lower()
        ]
        if not matches:
            continue
        print(f"\n{file.relative_to(BASE)}")
        for idx, line in matches[:8]:
            print(f"  {idx}: {line}")


if __name__ == "__main__":
    main()

