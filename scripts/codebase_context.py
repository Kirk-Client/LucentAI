"""Build and query a transparent lexical codebase index for Lucent in Colab."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SOURCE_SUFFIXES = {".c", ".cc", ".cpp", ".cs", ".css", ".go", ".html", ".java", ".js", ".jsx", ".kt", ".kts", ".md", ".php", ".py", ".rb", ".rs", ".sh", ".sql", ".swift", ".toml", ".ts", ".tsx", ".vue", ".xml", ".yaml", ".yml"}
SKIP_DIRS = {".git", ".next", ".venv", "__pycache__", "build", "coverage", "dist", "node_modules", "target", "vendor"}
MAX_FILE_BYTES = 250_000
LINES_PER_CHUNK = 120


def build_index(repo: Path, output: Path) -> int:
    repo = repo.resolve()
    rows = []
    for path in repo.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SOURCE_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(repo).parts) or path.stat().st_size > MAX_FILE_BYTES:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        relative = path.relative_to(repo).as_posix()
        for start in range(0, len(lines), LINES_PER_CHUNK):
            text = "\n".join(lines[start : start + LINES_PER_CHUNK])
            if text.strip():
                rows.append({"path": relative, "start_line": start + 1, "end_line": min(start + LINES_PER_CHUNK, len(lines)), "text": text})
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(rows)


def terms(value: str) -> set[str]:
    return set(re.findall(r"[A-Za-z_][A-Za-z0-9_]{1,}", value.lower()))


def retrieve(index: Path, query: str, limit: int = 6, max_chars: int = 24_000) -> str:
    wanted = terms(query)
    scored = []
    for line in index.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        overlap = len(wanted & terms(f"{row['path']}\n{row['text']}"))
        if overlap:
            scored.append((overlap, row))
    scored.sort(key=lambda item: (-item[0], item[1]["path"], item[1]["start_line"]))
    excerpts, size = [], 0
    for _, row in scored[:limit]:
        excerpt = f"### {row['path']}:{row['start_line']}-{row['end_line']}\n{row['text']}"
        if excerpts and size + len(excerpt) > max_chars:
            break
        excerpts.append(excerpt)
        size += len(excerpt)
    return "\n\n".join(excerpts) or "No matching repository context was found."


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(f"Indexed {build_index(args.repo, args.output)} code chunks in {args.output}")
