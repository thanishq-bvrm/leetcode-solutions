#!/usr/bin/env python3
"""Scan easy/, medium/, and hard/ directories and regenerate README.md stats and index."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"

DIFFICULTIES = ("easy", "medium", "hard")

LANG_BY_EXT: dict[str, str] = {
    ".py": "Python",
    ".cpp": "C++",
    ".cc": "C++",
    ".cxx": "C++",
    ".c": "C",
    ".java": "Java",
    ".js": "JavaScript",
    ".mjs": "JavaScript",
    ".ts": "TypeScript",
    ".go": "Go",
    ".rs": "Rust",
    ".cs": "C#",
    ".kt": "Kotlin",
    ".sql": "SQL",
    ".rb": "Ruby",
    ".swift": "Swift",
    ".php": "PHP",
}

DIFFICULTY_DISPLAY = {
    "easy": "Easy",
    "medium": "Medium",
    "hard": "Hard",
}

DIFFICULTY_BADGE_COLORS = {
    "total": "blue",
    "easy": "brightgreen",
    "medium": "orange",
    "hard": "red",
}

FOLDER_RE = re.compile(r"^(\d+)[-_.\s]+(.+)$")
FIELD_RE = {
    "url": re.compile(r"\*\*LeetCode:\*\*\s*\[[^\]]*\]\((https?://[^)\s]+)\)", re.IGNORECASE),
    "topics": re.compile(r"\*\*Topics:\*\*\s*(.+)", re.IGNORECASE),
    "time": re.compile(r"\*\*Time(?:\s+Complexity)?:\*\*\s*`?([^`\n—]+?)`?(?:\s+—|\s*$)", re.IGNORECASE),
    "space": re.compile(r"\*\*Space(?:\s+Complexity)?:\*\*\s*`?([^`\n—]+?)`?(?:\s+—|\s*$)", re.IGNORECASE),
}


@dataclass
class ProblemEntry:
    problem_id: int | None
    title: str
    difficulty: str
    rel_dir: str
    url: str | None = None
    topics: str = "—"
    time_complexity: str = "—"
    space_complexity: str = "—"
    solutions: list[tuple[str, str]] = field(default_factory=list)  # (label, rel_path)


def humanize_slug(slug: str) -> str:
    words = [w for w in re.split(r"[-_.\s]+", slug.strip()) if w]
    acronyms = {"lru", "lfu", "bst", "dfs", "bfs", "dp", "sql", "ip", "gcd", "lcm", "xor", "utf"}
    formatted = []
    for word in words:
        if word.lower() in acronyms:
            formatted.append(word.upper())
        elif word.lower() in {"ii", "iii", "iv", "vi", "vii", "viii"}:
            formatted.append(word.upper())
        else:
            formatted.append(word.capitalize())
    return " ".join(formatted)


def parse_id_and_title(name: str) -> tuple[int | None, str]:
    match = FOLDER_RE.match(name)
    if match:
        return int(match.group(1)), humanize_slug(match.group(2))
    return None, humanize_slug(name)


def parse_readme_metadata(readme_path: Path) -> dict[str, str]:
    if not readme_path.is_file():
        return {}
    text = readme_path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    for key, pattern in FIELD_RE.items():
        match = pattern.search(text)
        if match:
            value = match.group(1).strip()
            if value and value != "<!--":
                meta[key] = value
    heading = re.search(r"^#\s*(\d+)\.\s*(.+)$", text, re.MULTILINE)
    if heading:
        meta["id"] = heading.group(1).strip()
        meta["title"] = heading.group(2).strip()
    return meta


def encode_rel_path(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    return "/".join(quote(part) for part in rel.split("/"))


def collect_solutions_in_dir(folder: Path) -> list[tuple[str, str]]:
    solutions: list[tuple[str, str]] = []
    for item in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        if item.is_file() and item.suffix.lower() in LANG_BY_EXT:
            lang = LANG_BY_EXT[item.suffix.lower()]
            solutions.append((lang, encode_rel_path(item)))
    return solutions


def scan_problems() -> list[ProblemEntry]:
    entries: list[ProblemEntry] = []

    for diff in DIFFICULTIES:
        diff_dir = ROOT / diff
        if not diff_dir.is_dir():
            continue

        for item in sorted(diff_dir.iterdir(), key=lambda p: p.name.lower()):
            if item.name.startswith(".") or item.name.lower() == "readme.md":
                continue

            if item.is_dir():
                solutions = collect_solutions_in_dir(item)
                if not solutions:
                    continue
                prob_id, title = parse_id_and_title(item.name)
                meta = parse_readme_metadata(item / "README.md")
                if prob_id is None and "id" in meta:
                    prob_id = int(meta["id"])
                if "title" in meta:
                    title = meta["title"]
                entries.append(
                    ProblemEntry(
                        problem_id=prob_id,
                        title=title,
                        difficulty=diff,
                        rel_dir=encode_rel_path(item),
                        url=meta.get("url"),
                        topics=meta.get("topics") or "—",
                        time_complexity=meta.get("time") or "—",
                        space_complexity=meta.get("space") or "—",
                        solutions=solutions,
                    )
                )
            elif item.is_file() and item.suffix.lower() in LANG_BY_EXT:
                prob_id, title = parse_id_and_title(item.stem)
                lang = LANG_BY_EXT[item.suffix.lower()]
                entries.append(
                    ProblemEntry(
                        problem_id=prob_id,
                        title=title,
                        difficulty=diff,
                        rel_dir=encode_rel_path(item),
                        solutions=[(lang, encode_rel_path(item))],
                    )
                )

    entries.sort(key=lambda e: (e.problem_id is None, e.problem_id or 0, e.title.lower()))
    return entries


def escape_cell(value: str) -> str:
    return value.replace("|", "\\|").strip()


def build_badges(counts: dict[str, int]) -> str:
    total = counts["easy"] + counts["medium"] + counts["hard"]
    return "\n".join(
        [
            f"![Total Solved](https://img.shields.io/badge/Total%20Solved-{total}-{DIFFICULTY_BADGE_COLORS['total']}?style=flat-square)",
            f"![Easy](https://img.shields.io/badge/Easy-{counts['easy']}-{DIFFICULTY_BADGE_COLORS['easy']}?style=flat-square)",
            f"![Medium](https://img.shields.io/badge/Medium-{counts['medium']}-{DIFFICULTY_BADGE_COLORS['medium']}?style=flat-square)",
            f"![Hard](https://img.shields.io/badge/Hard-{counts['hard']}-{DIFFICULTY_BADGE_COLORS['hard']}?style=flat-square)",
        ]
    )


def build_progress_summary(counts: dict[str, int], entries: list[ProblemEntry]) -> str:
    total = counts["easy"] + counts["medium"] + counts["hard"]
    lines = [
        "| Difficulty | Solved |",
        "| :--- | :---: |",
        f"| Easy | {counts['easy']} |",
        f"| Medium | {counts['medium']} |",
        f"| Hard | {counts['hard']} |",
        f"| **Total** | **{total}** |",
    ]

    lang_counts: dict[str, int] = {}
    for entry in entries:
        seen_langs = {lang for lang, _ in entry.solutions}
        for lang in seen_langs:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1

    if lang_counts:
        lines.extend(
            [
                "",
                "| Language | Problems |",
                "| :--- | :---: |",
            ]
        )
        for lang, count in sorted(lang_counts.items(), key=lambda kv: (-kv[1], kv[0])):
            lines.append(f"| {lang} | {count} |")

    return "\n".join(lines)


def build_problems_table(entries: list[ProblemEntry]) -> str:
    if not entries:
        return "*No solutions added yet. Add your first submission or run `scripts/new_problem.py` to populate this table.*"

    lines = [
        "| # | Problem | Difficulty | Topics | Solution(s) | Time | Space |",
        "| :---: | :--- | :---: | :--- | :--- | :---: | :---: |",
    ]

    for entry in entries:
        id_str = f"{entry.problem_id:04d}" if entry.problem_id is not None else "—"
        title_cell = f"[{escape_cell(entry.title)}]({entry.url})" if entry.url else escape_cell(entry.title)
        diff_cell = DIFFICULTY_DISPLAY[entry.difficulty]
        topics_cell = escape_cell(entry.topics)

        # Deduplicate repeated labels cleanly if multiple files share a language
        counts_by_lang: dict[str, int] = {}
        sol_links: list[str] = []
        for lang, path in entry.solutions:
            counts_by_lang[lang] = counts_by_lang.get(lang, 0) + 1
            idx = counts_by_lang[lang]
            label = lang if idx == 1 else f"{lang} #{idx}"
            sol_links.append(f"[{label}]({path})")
        sol_cell = " · ".join(sol_links)

        time_cell = f"`{escape_cell(entry.time_complexity)}`" if entry.time_complexity != "—" else "—"
        space_cell = f"`{escape_cell(entry.space_complexity)}`" if entry.space_complexity != "—" else "—"

        lines.append(f"| {id_str} | {title_cell} | {diff_cell} | {topics_cell} | {sol_cell} | {time_cell} | {space_cell} |")

    return "\n".join(lines)


def replace_section(content: str, marker: str, replacement: str) -> str:
    start_tag = f"<!-- {marker}:START -->"
    end_tag = f"<!-- {marker}:END -->"
    pattern = re.compile(rf"({re.escape(start_tag)}\n)(.*?)(\n{re.escape(end_tag)})", re.DOTALL)
    if not pattern.search(content):
        raise ValueError(f"Missing marker pair {start_tag} / {end_tag} in {README_PATH}")
    return pattern.sub(rf"\1{replacement}\3", content, count=1)


def main() -> int:
    if not README_PATH.is_file():
        print(f"Error: {README_PATH} not found.", file=sys.stderr)
        return 1

    entries = scan_problems()
    counts = {diff: sum(1 for e in entries if e.difficulty == diff) for diff in DIFFICULTIES}

    original = README_PATH.read_text(encoding="utf-8")
    updated = replace_section(original, "STATS_BADGES", build_badges(counts))
    updated = replace_section(updated, "PROGRESS_SUMMARY", build_progress_summary(counts, entries))
    updated = replace_section(updated, "PROBLEMS_TABLE", build_problems_table(entries))

    if updated != original:
        README_PATH.write_text(updated, encoding="utf-8", newline="\n")
        print(f"Updated README.md ({len(entries)} problem(s) indexed).")
    else:
        print(f"README.md already up to date ({len(entries)} problem(s) indexed).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
