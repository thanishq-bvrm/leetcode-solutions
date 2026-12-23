# 136. Single Number

- **LeetCode:** [136. Single Number](https://leetcode.com/problems/single-number/)
- **Difficulty:** Easy
- **Topics:** Arrays, Bit Manipulation, XOR Trick, Hash Set
- **Language:** C++
- **Solved Date:** 2026-12-22 (Day 3 · 10 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`

## Approach

Use an `unordered_set<int>` to cancel paired elements: insert a number the first time it appears and erase it the second time. After traversing `nums`, the single unpaired element is the only value left in the set (`*set.begin()`).

## Complexity Analysis

- **Time:** `O(n)` average — single pass with constant average-time hash-set operations.
- **Space:** `O(n)` — holds up to `(n + 1) / 2` distinct elements at once.

## Follow-up / Optimization Note

- Uses C++20 `unordered_set::contains()`.
- XORing all elements together achieves `O(n)` time and `O(1)` extra space since `a ^ a = 0` and `a ^ 0 = a`.
