# 724. Find Pivot Index

- **LeetCode:** [724. Find Pivot Index](https://leetcode.com/problems/find-pivot-index/)
- **Difficulty:** Easy
- **Topics:** Arrays, Prefix Sum
- **Language:** C++
- **Solved Date:** 2026-12-29 (Day 6 · 15 min)
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`

## Approach

For each index `i`, compute the sum of elements strictly to the left (`sumleft[i]`) and strictly to the right (`sumright[i]`) using `std::accumulate`. Then scan left to right and return the first index where `sumleft[i] == sumright[i]`, or `-1` if none exists.

## Complexity Analysis

- **Time:** `O(n^2)` — each iteration calls `std::accumulate` across `n - 1` elements total.
- **Space:** `O(n)` — stores the `sumleft` and `sumright` vectors of size `n`.

## Follow-up / Optimization Note

- Computing `totalSum` once and sweeping left to right with a running `leftSum` (`rightSum = totalSum - leftSum - nums[i]`) reduces complexity to `O(n)` time and `O(1)` space.
