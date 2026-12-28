# 1470. Shuffle the Array

- **LeetCode:** [1470. Shuffle the Array](https://leetcode.com/problems/shuffle-the-array/)
- **Difficulty:** Easy
- **Topics:** Arrays, Two Pointers, Bit Manipulation
- **Language:** C++
- **Solved Date:** 2026-12-28 (Day 5 · 10 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`

## Approach

Split `nums` into two halves (`first` containing `[0, n)` and `second` containing `[n, 2n)`), then interleave elements by pushing `first[i]` and `second[i]` alternately into `res` for `i = 0..n-1`.

## Complexity Analysis

- **Time:** `O(n)` — copies the two halves and interleaves `n` pairs in linear time.
- **Space:** `O(n)` auxiliary — stores `first` and `second` vectors of size `n` each (excluding output vector `res`).

## Follow-up / Optimization Note

- Reading `nums[i]` and `nums[i + n]` directly eliminates the `first` and `second` copies, reducing auxiliary space to `O(1)` (excluding `res`).
