# LeetCode Solutions

<!-- STATS_BADGES:START -->
![Total Solved](https://img.shields.io/badge/Total%20Solved-17-blue?style=flat-square)
![Easy](https://img.shields.io/badge/Easy-16-brightgreen?style=flat-square)
![Medium](https://img.shields.io/badge/Medium-1-orange?style=flat-square)
![Hard](https://img.shields.io/badge/Hard-0-red?style=flat-square)
<!-- STATS_BADGES:END -->
[![Update README](https://github.com/thanishq-bvrm/leetcode-solutions/actions/workflows/update-readme.yml/badge.svg)](https://github.com/thanishq-bvrm/leetcode-solutions/actions/workflows/update-readme.yml)

My personal collection of [LeetCode](https://leetcode.com/) solutions organized by difficulty, with approach notes and complexity analysis.

---

## Progress Overview

<!-- PROGRESS_SUMMARY:START -->
| Difficulty | Solved |
| :--- | :---: |
| Easy | 16 |
| Medium | 1 |
| Hard | 0 |
| **Total** | **17** |

| Language | Problems |
| :--- | :---: |
| C++ | 17 |
<!-- PROGRESS_SUMMARY:END -->

---

## Repository Structure

```text
leetcode-solutions/
├── easy/        # Easy difficulty problems
├── medium/      # Medium difficulty problems
├── hard/        # Hard difficulty problems
└── README.md
```

Each problem lives in its own folder with its solution file(s) and notes:

```text
<difficulty>/<id>-<problem-slug>/
├── README.md
└── solution.<ext>
```

---

## Problem Index

<!-- PROBLEMS_TABLE:START -->
| # | Problem | Difficulty | Topics | Solution(s) | Time | Space |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: |
| 0001 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Arrays, Hash Map, Two Pointers | [C++](easy/0001-two-sum/solution.cpp) | `O(n^2)` | `O(1)` |
| 0026 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Arrays, Two Pointers, In-Place Modification | [C++](easy/0026-remove-duplicates-from-sorted-array/solution.cpp) | `O(n)` | `O(1)` |
| 0066 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy | Arrays, Math, Simulation | [C++](easy/0066-plus-one/solution.cpp) | `O(n)` | `O(1)` |
| 0088 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Arrays, Two Pointers, In-Place Modification, Sorting | [C++](easy/0088-merge-sorted-array/solution.cpp) | `O((m + n) log(m + n))` | `O(log(m + n))` |
| 0118 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | Easy | Arrays, Math, Combinatorics, 2D DP | [C++](easy/0118-pascals-triangle/solution.cpp) | `O(numRows^2)` | `O(1)` |
| 0121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Arrays, Greedy, Sliding Window, 1D DP | [C++](easy/0121-best-time-to-buy-and-sell-stock/solution.cpp) | `O(n)` | `O(1)` |
| 0136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | Arrays, Bit Manipulation, XOR Trick, Hash Set | [C++](easy/0136-single-number/solution.cpp) | `O(n)` | `O(n)` |
| 0217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays, Hash Set, Sorting | [C++](easy/0217-contains-duplicate/solution.cpp) | `O(n)` | `O(n)` |
| 0238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Arrays, Prefix Sum, Dynamic Programming | [C++](medium/0238-product-of-array-except-self/solution.cpp) | `O(n)` | `O(n)` |
| 0268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | Arrays, Math, Bit Manipulation, XOR Trick | [C++](easy/0268-missing-number/solution.cpp) | `O(n)` | `O(1)` |
| 0283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | Arrays, Two Pointers, In-Place Modification | [C++](easy/0283-move-zeroes/solution.cpp) | `O(n^2)` | `O(n)` |
| 0350 | [Intersection of Two Arrays II](https://leetcode.com/problems/intersection-of-two-arrays-ii/) | Easy | Arrays, Hash Map, Frequency Counting, Two Pointers | [C++](easy/0350-intersection-of-two-arrays-ii/solution.cpp) | `O(n log n + m log m + k^2)` | `O(log n + log m)` |
| 0448 | [Find All Numbers Disappeared in an Array](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) | Easy | Arrays, Cyclic Sort / Index Marking | [C++](easy/0448-find-all-numbers-disappeared-in-an-array/solution.cpp) | `O(n)` | `O(n)` |
| 0724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy | Arrays, Prefix Sum | [C++](easy/0724-find-pivot-index/solution.cpp) | `O(n^2)` | `O(n)` |
| 1470 | [Shuffle the Array](https://leetcode.com/problems/shuffle-the-array/) | Easy | Arrays, Two Pointers, Bit Manipulation | [C++](easy/1470-shuffle-the-array/solution.cpp) | `O(n)` | `O(n)` |
| 1480 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | Easy | Arrays, Prefix Sum, In-Place Modification | [C++](easy/1480-running-sum-of-1d-array/solution.cpp) | `O(n)` | `O(1)` |
| 1672 | [Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/) | Easy | Arrays, 2D Matrix | [C++](easy/1672-richest-customer-wealth/solution.cpp) | `O(m * n)` | `O(m)` |
<!-- PROBLEMS_TABLE:END -->
