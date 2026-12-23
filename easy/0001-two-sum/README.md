# 1. Two Sum

- **LeetCode:** [1. Two Sum](https://leetcode.com/problems/two-sum/)
- **Difficulty:** Easy
- **Topics:** Arrays, Hash Map, Two Pointers
- **Language:** C++
- **Solved Date:** 2026-12-14 (Day 1 · 15 min)
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(1)`

## Approach

For each element `nums[i]`, compute the complement `y = target - nums[i]` and scan the array with index `j` to find a different index (`i != j`) where `nums[j] == y`. Return `{i, j}` as soon as a valid pair is found.

## Complexity Analysis

- **Time:** `O(n^2)` — nested traversal over `nums` in the worst case.
- **Space:** `O(1)` — uses only constant extra space.

## Follow-up / Optimization Note

- A hash map (`unordered_map<int, int>`) storing seen values and their indices reduces time complexity to `O(n)` at the cost of `O(n)` extra space.
