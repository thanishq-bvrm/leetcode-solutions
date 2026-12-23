# 268. Missing Number

- **LeetCode:** [268. Missing Number](https://leetcode.com/problems/missing-number/)
- **Difficulty:** Easy
- **Topics:** Arrays, Math, Bit Manipulation, XOR Trick
- **Language:** C++
- **Solved Date:** 2026-12-22 (Day 3 · 15 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`

## Approach

Compute the actual sum of all elements in `nums`, then subtract it from the expected Gauss sum `n * (n + 1) / 2` of numbers in `[0, n]`. The difference is the missing number.

## Complexity Analysis

- **Time:** `O(n)` — single linear pass to sum `nums`.
- **Space:** `O(1)` — uses only constant extra integer variables.

## Notes

- Alternative: XORing all indices `0..n` with all elements in `nums` also runs in `O(n)` time and `O(1)` space while avoiding any risk of integer overflow in `n * (n + 1)` for very large `n`.
