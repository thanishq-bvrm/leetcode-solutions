# Contributing & Repository Conventions

This document outlines the naming, structure, and commit conventions used to keep this repository clean, searchable, and easy to review.

## Folder & File Naming

Place each problem under its corresponding difficulty directory (`easy/`, `medium/`, or `hard/`):

```text
<difficulty>/<4-digit-id>-<kebab-case-title>/
├── README.md          # Approach, intuition, complexity, and edge cases
└── solution.<ext>     # Clean, accepted implementation
```

Examples:
- `easy/0001-two-sum/solution.py`
- `medium/0146-lru-cache/solution.cpp`
- `hard/0042-trapping-rain-water/solution.java`

Multiple language solutions for the same problem can live side by side in the same folder (e.g., `solution.py` and `solution.cpp`).

## Scaffolding a Problem

Use the helper script so folders and metadata stay consistent:

```bash
python scripts/new_problem.py \
  --id 1 \
  --title "Two Sum" \
  --difficulty easy \
  --topics "Array,Hash Table" \
  --lang python
```

## Write-Up Guidelines

Include a short `README.md` alongside each solution covering:
- **Problem link** and **Difficulty**
- **Topics / Patterns** (e.g., Two Pointers, Sliding Window, Dynamic Programming)
- **Approach / Intuition** (brief, crisp reasoning)
- **Complexity Analysis** (`Time` and `Space`)

See [`templates/solution-README.md`](templates/solution-README.md) for the exact format parsed by `scripts/update_readme.py`.

## Commit Message Convention

Use clear, consistent commit messages:

- New solution: `solve(easy): 0001 two sum [python]`
- Alternative language: `solve(medium): 0146 lru cache [cpp]`
- Optimization / refactor: `refactor(hard): 0042 trapping rain water to O(1) space`
- Docs / tooling: `docs: ...` or `chore: ...`

## Automated README Updates

When changes under `easy/`, `medium/`, or `hard/` are pushed to `main`, the GitHub Actions workflow automatically executes `scripts/update_readme.py` to refresh the badges, counts, and index table in `README.md`.
