# 88. Merge Sorted Array

- **LeetCode:** [88. Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)
- **Difficulty:** Easy
- **Topics:** Arrays, Two Pointers, In-Place Modification, Sorting
- **Language:** C++
- **Solved Date:** 2026-12-21 (Day 2 · 15 min)
- **Time Complexity:** `O((m + n) log(m + n))`
- **Space Complexity:** `O(log(m + n))`

## Approach

Copy all `n` elements from `nums2` into the trailing placeholder slots of `nums1` starting at index `m`, then sort the entire `nums1` vector using `std::sort`.

## Complexity Analysis

- **Time:** `O((m + n) log(m + n))` — `O(n)` copy followed by `std::sort` over `m + n` elements.
- **Space:** `O(log(m + n))` — auxiliary stack space used by C++ `std::sort` (introsort); no extra array is allocated.

## Follow-up / Optimization Note

- Because both `nums1` (first `m` elements) and `nums2` are already sorted, merging backwards from index `m + n - 1` using three pointers runs in `O(m + n)` time and `O(1)` space.
