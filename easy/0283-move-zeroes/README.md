# 283. Move Zeroes

- **LeetCode:** [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)
- **Difficulty:** Easy
- **Topics:** Arrays, Two Pointers, In-Place Modification
- **Language:** C++
- **Solved Date:** 2026-12-21 (Day 2 · 15 min)
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`

## Approach

1. Count how many `0`s exist in the original `n` elements.
2. Append `count` zeroes to the end of `nums`.
3. Traverse the original range backwards (`n - 1` down to `0`) and erase each `0` so the remaining non-zero elements stay in their original relative order and indices don't shift before being visited.

## Complexity Analysis

- **Time:** `O(n^2)` worst case — each `vector::erase` shifts elements after index `i`, which takes up to `O(n)` per zero erased.
- **Space:** `O(n)` peak — `push_back` temporarily grows `nums` to size `n + count` (up to `2n`) before erasing the original zeroes.

## Follow-up / Optimization Note

- Using a two-pointer write index (swapping each non-zero forward as you scan) achieves `O(n)` time and `O(1)` extra space without shifting or resizing the vector.
