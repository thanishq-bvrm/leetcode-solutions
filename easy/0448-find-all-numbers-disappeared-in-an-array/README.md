# 448. Find All Numbers Disappeared in an Array

- **LeetCode:** [448. Find All Numbers Disappeared in an Array](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)
- **Difficulty:** Easy
- **Topics:** Arrays, Cyclic Sort / Index Marking
- **Language:** C++
- **Solved Date:** 2026-12-23 (Day 4 · 15 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`

## Approach

Create a frequency array `hash` of size `n + 1` initialized to `0`:
1. Count each occurrence by incrementing `hash[nums[i]]`.
2. Scan indices `1` through `n`; every index with `hash[i] == 0` is missing from `nums` and pushed to `res`.

## Complexity Analysis

- **Time:** `O(n)` — two linear passes over arrays of size `n` / `n + 1`.
- **Space:** `O(n)` — uses the auxiliary `hash` frequency vector of size `n + 1` (excluding output `res`).

## Follow-up / Optimization Note

- Negating `nums[abs(x) - 1]` in place marks seen numbers without an extra array, reducing auxiliary space to `O(1)` (excluding `res`).
