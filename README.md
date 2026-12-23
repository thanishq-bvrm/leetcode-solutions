# LeetCode Solutions

<!-- STATS_BADGES:START -->
![Total Solved](https://img.shields.io/badge/Total%20Solved-0-blue?style=flat-square)
![Easy](https://img.shields.io/badge/Easy-0-brightgreen?style=flat-square)
![Medium](https://img.shields.io/badge/Medium-0-orange?style=flat-square)
![Hard](https://img.shields.io/badge/Hard-0-red?style=flat-square)
<!-- STATS_BADGES:END -->
[![Update README](https://github.com/thanishq-bvrm/leetcode-solutions/actions/workflows/update-readme.yml/badge.svg)](https://github.com/thanishq-bvrm/leetcode-solutions/actions/workflows/update-readme.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg?style=flat-square)](LICENSE)

A structured collection of my [LeetCode](https://leetcode.com/) submissions organized by difficulty, complete with intuition notes, time/space complexity analysis, and automated README progress tracking.

---

## Progress Overview

<!-- PROGRESS_SUMMARY:START -->
| Difficulty | Solved |
| :--- | :---: |
| Easy | 0 |
| Medium | 0 |
| Hard | 0 |
| **Total** | **0** |
<!-- PROGRESS_SUMMARY:END -->

---

## Repository Structure

```text
leetcode-solutions/
├── .github/
│   └── workflows/
│       └── update-readme.yml      # Auto-updates badges & problem index on push
├── easy/                          # Easy difficulty problems
├── medium/                        # Medium difficulty problems
├── hard/                          # Hard difficulty problems
├── scripts/
│   ├── new_problem.py             # Scaffold a new problem folder & starter file
│   └── update_readme.py           # Scan solutions & regenerate README stats/index
├── templates/
│   └── solution-README.md         # Standard write-up template
├── .editorconfig                  # Consistent formatting across languages
├── .gitignore                     # Build artifacts, caches, and IDE files
├── CONTRIBUTING.md                # Naming conventions & commit guidelines
├── LICENSE                        # MIT License
└── README.md
```

Each problem lives in its own folder under `easy/`, `medium/`, or `hard/`:

```text
<difficulty>/<id>-<problem-slug>/
├── README.md        # Problem link, topics, approach, and complexity analysis
└── solution.<ext>   # Accepted submission (supports multiple languages per folder)
```

---

## Adding a Solution

Use the built-in helper script to scaffold a new problem folder and starter solution file (it automatically updates this README too):

```bash
python scripts/new_problem.py \
  --id 1 \
  --title "Two Sum" \
  --difficulty easy \
  --topics "Array,Hash Table" \
  --lang python
```

Supported `--lang` values: `python`, `cpp`, `java`, `javascript`, `typescript`, `go`, `rust`, `c`, `csharp`, `kotlin`, `sql`.

You can also add solution folders manually — see [CONTRIBUTING.md](CONTRIBUTING.md) for naming conventions and commit message style. Whenever solutions are pushed to `main`, GitHub Actions automatically runs `scripts/update_readme.py` to refresh the badges, counts, and index table below.

To regenerate locally at any time:

```bash
python scripts/update_readme.py
```

---

## Problem Index

<!-- PROBLEMS_TABLE:START -->
*No solutions added yet. Add your first submission or run `scripts/new_problem.py` to populate this table.*
<!-- PROBLEMS_TABLE:END -->

---

## License

This repository is licensed under the [MIT License](LICENSE).
