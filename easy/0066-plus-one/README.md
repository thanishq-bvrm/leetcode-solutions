# 66. Plus One

- **LeetCode:** [66. Plus One](https://leetcode.com/problems/plus-one/)
- **Difficulty:** Easy
- **Topics:** Arrays, Math, Simulation
- **Language:** C++
- **Solved Date:** 2026-12-21 (Day 2 · 10 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`

## Approach

Traverse `digits` from the least significant digit to the most significant digit:
- If the current digit is less than `9`, increment it and return immediately.
- If it is `9`, set it to `0` and continue propagating the carry.
- If all digits were `9`, the loop finishes and we insert `1` at the front of `digits`.

## Complexity Analysis

- **Time:** `O(n)` — single reverse pass (plus a single `O(n)` shift when every digit is `9`).
- **Space:** `O(1)` auxiliary — modifies `digits` in place (only allocating an extra slot in the all-`9` edge case).

## Edge Cases

- All `9`s (e.g., `[9, 9, 9]` → `[1, 0, 0, 0]`) handled by inserting `1` at index `0`.
