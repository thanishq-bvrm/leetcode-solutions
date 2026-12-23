# 217. Contains Duplicate

- **LeetCode:** [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)
- **Difficulty:** Easy
- **Topics:** Arrays, Hash Set, Sorting
- **Language:** C++
- **Solved Date:** 2026-12-14 (Day 1 · 15 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`

## Approach

Maintain an `unordered_set<int>` of elements seen so far. As we scan through `nums`, insert each unseen value; if a value is already present (`s.contains(nums[i])`), immediately return `true`. If the loop completes without duplicates, return `false`.

## Complexity Analysis

- **Time:** `O(n)` average — single pass with constant average-time hash-set lookups and insertions (`O(n^2)` worst case under pathological hash collisions).
- **Space:** `O(n)` — stores up to `n` distinct elements in the hash set.

## Notes

- Uses C++20 `unordered_set::contains()`.
- Alternative: sorting first reduces extra space to `O(1)` (or `O(log n)` stack) with `O(n log n)` time.
