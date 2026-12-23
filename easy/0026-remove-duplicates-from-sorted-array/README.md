# 26. Remove Duplicates from Sorted Array

- **LeetCode:** [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- **Difficulty:** Easy
- **Topics:** Arrays, Two Pointers, In-Place Modification
- **Language:** C++
- **Solved Date:** 2026-12-14 (Day 1 · 15 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`

## Approach

Use two pointers on the sorted array: `i` tracks the index of the last unique element placed, and `j` scans forward from index `1`. Whenever `nums[j] != nums[i]`, advance `i` and copy `nums[j]` into `nums[i]`. Return `i + 1` as the count of unique elements.

## Complexity Analysis

- **Time:** `O(n)` — single linear pass through `nums`.
- **Space:** `O(1)` — modifies the array in place using two index variables.

## Edge Cases

- Relies on LeetCode's constraint that `nums` is non-empty (`nums.size() >= 1`).
