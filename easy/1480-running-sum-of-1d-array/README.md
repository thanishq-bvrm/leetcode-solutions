# 1480. Running Sum of 1d Array

- **LeetCode:** [1480. Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/)
- **Difficulty:** Easy
- **Topics:** Arrays, Prefix Sum, In-Place Modification
- **Language:** C++
- **Solved Date:** 2026-12-28 (Day 5 · 10 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`

## Approach

Maintain a running total `sum` while iterating through `nums` from left to right. At each index `i`, add `nums[i]` to `sum` and store the cumulative value in `res[i]`.

## Complexity Analysis

- **Time:** `O(n)` — single linear pass over `nums`.
- **Space:** `O(1)` auxiliary — uses only constant extra variables (excluding the returned prefix-sum vector `res` of size `n`).
