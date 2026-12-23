# 238. Product of Array Except Self

- **LeetCode:** [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- **Difficulty:** Medium
- **Topics:** Arrays, Prefix Sum, Dynamic Programming
- **Language:** C++
- **Solved Date:** 2026-12-23 (Day 4 · 25 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`

## Approach

Precompute two arrays without using division:
1. `prefix[i]` stores the product of all elements strictly to the left of index `i`.
2. `suffix[i]` stores the product of all elements strictly to the right of index `i`.
3. Multiply `prefix[i] * suffix[i]` for every index `i` to build `answer`.

## Complexity Analysis

- **Time:** `O(n)` — three linear passes over `nums`.
- **Space:** `O(n)` — uses two auxiliary arrays (`prefix` and `suffix`) of size `n`.

## Follow-up / Optimization Note

- You can reduce auxiliary space to `O(1)` (excluding `answer`) by storing prefix products directly in `answer` and sweeping backwards with a single running suffix product variable.
