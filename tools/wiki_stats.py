#!/usr/bin/env python3
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
DOCS = {"README.md", "INDEX.md"}


def md_files(path: Path, include_docs: bool = True) -> list[Path]:
    if not path.exists():
        return []
    return [
        file
        for file in path.rglob("*.md")
        if not file.name.startswith("_") and not file.name.startswith(".")
        and (include_docs or file.name not in DOCS)
    ]


def count_words(path: Path) -> int:
    return len(path.read_text(encoding="utf-8", errors="ignore").split())


def main():
    raw = md_files(BASE / "raw", include_docs=False)
    sources = md_files(BASE / "wiki" / "sources")
    concepts = md_files(BASE / "wiki" / "concepts")
    ideas = md_files(BASE / "inspiration" / "ideas")
    connections = md_files(BASE / "inspiration" / "connections")
    sketches = md_files(BASE / "inspiration" / "sketches")
    outputs = [
        file
        for file in (BASE / "outputs").rglob("*")
        if file.is_file() and not file.name.startswith(".") and file.name not in DOCS
    ] if (BASE / "outputs").exists() else []

    wiki_words = sum(count_words(file) for file in md_files(BASE / "wiki"))

    print("LLM Wiki + Inspiration Layer Stats")
    print("=" * 40)
    print(f"Raw sources:     {len(raw)}")
    print(f"Source pages:    {len(sources)}")
    print(f"Concept pages:   {len(concepts)}")
    print(f"Ideas:           {len(ideas)}")
    print(f"Connections:     {len(connections)}")
    print(f"Sketches:        {len(sketches)}")
    print(f"Outputs:         {len(outputs)}")
    print(f"Wiki words:      {wiki_words:,}")


if __name__ == "__main__":
    main()
