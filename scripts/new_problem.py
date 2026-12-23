#!/usr/bin/env python3
"""Scaffold a new LeetCode problem directory and starter solution file."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = ROOT / "templates" / "solution-README.md"

LANG_CONFIG: dict[str, tuple[str, str]] = {
    "python": (".py", "#"),
    "cpp": (".cpp", "//"),
    "c": (".c", "//"),
    "java": (".java", "//"),
    "javascript": (".js", "//"),
    "typescript": (".ts", "//"),
    "go": (".go", "//"),
    "rust": (".rs", "//"),
    "csharp": (".cs", "//"),
    "kotlin": (".kt", "//"),
    "sql": (".sql", "--"),
}


def slugify(title: str) -> str:
    slug = title.strip().lower()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    return slug.strip("-")


def build_starter_code(
    problem_id: int,
    title: str,
    difficulty: str,
    url: str,
    lang: str,
    time_c: str,
    space_c: str,
) -> str:
    _, cmt = LANG_CONFIG[lang]
    header = "\n".join(
        [
            f"{cmt} {problem_id}. {title} ({difficulty.capitalize()})",
            f"{cmt} LeetCode: {url}",
            f"{cmt} Time Complexity: {time_c}",
            f"{cmt} Space Complexity: {space_c}",
        ]
    )

    stubs = {
        "python": "\n\nclass Solution:\n    pass\n",
        "cpp": "\n\nclass Solution {\npublic:\n\n};\n",
        "c": "\n\n",
        "java": "\n\nclass Solution {\n\n}\n",
        "javascript": "\n\n",
        "typescript": "\n\n",
        "go": "\n\npackage main\n",
        "rust": "\n\nimpl Solution {\n\n}\n",
        "csharp": "\n\npublic class Solution {\n\n}\n",
        "kotlin": "\n\nclass Solution {\n\n}\n",
        "sql": "\n\n",
    }
    return header + stubs[lang]


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new LeetCode problem folder.")
    parser.add_argument("--id", type=int, required=True, help="LeetCode problem number (e.g. 1)")
    parser.add_argument("--title", type=str, required=True, help='Problem title (e.g. "Two Sum")')
    parser.add_argument(
        "--difficulty",
        choices=("easy", "medium", "hard"),
        required=True,
        help="Problem difficulty",
    )
    parser.add_argument(
        "--lang",
        choices=tuple(LANG_CONFIG.keys()),
        default="python",
        help="Starter solution language (default: python)",
    )
    parser.add_argument("--topics", type=str, default="TBD", help='Comma-separated topics (e.g. "Array,Hash Table")')
    parser.add_argument("--url", type=str, default="", help="LeetCode problem URL (auto-generated if omitted)")
    parser.add_argument("--time", dest="time_c", type=str, default="O(?)", help="Time complexity (default: O(?))")
    parser.add_argument("--space", dest="space_c", type=str, default="O(?)", help="Space complexity (default: O(?))")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    parser.add_argument("--no-update", action="store_true", help="Skip updating README.md")
    args = parser.parse_args()

    slug = slugify(args.title)
    if not slug:
        print("Error: title produced an empty slug.", file=sys.stderr)
        return 1

    url = args.url.strip() or f"https://leetcode.com/problems/{slug}/"
    topics = ", ".join(t.strip() for t in args.topics.split(",") if t.strip()) or "TBD"
    ext, _ = LANG_CONFIG[args.lang]

    problem_dir = ROOT / args.difficulty / f"{args.id:04d}-{slug}"
    problem_dir.mkdir(parents=True, exist_ok=True)

    readme_file = problem_dir / "README.md"
    if not readme_file.exists() or args.force:
        template = TEMPLATE_PATH.read_text(encoding="utf-8")
        rendered = template.format(
            id=args.id,
            title=args.title.strip(),
            url=url,
            difficulty=args.difficulty.capitalize(),
            topics=topics,
            time=args.time_c,
            space=args.space_c,
        )
        readme_file.write_text(rendered, encoding="utf-8", newline="\n")
        print(f"Created {readme_file.relative_to(ROOT).as_posix()}")
    else:
        print(f"Skipped existing {readme_file.relative_to(ROOT).as_posix()} (use --force to overwrite)")

    sol_file = problem_dir / f"solution{ext}"
    if not sol_file.exists() or args.force:
        starter = build_starter_code(args.id, args.title.strip(), args.difficulty, url, args.lang, args.time_c, args.space_c)
        sol_file.write_text(starter, encoding="utf-8", newline="\n")
        print(f"Created {sol_file.relative_to(ROOT).as_posix()}")
    else:
        print(f"Skipped existing {sol_file.relative_to(ROOT).as_posix()} (use --force to overwrite)")

    if not args.no_update:
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "update_readme.py")], check=False)
        return result.returncode

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
