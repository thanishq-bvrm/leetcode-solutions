# 350. Intersection of Two Arrays II

- **LeetCode:** [350. Intersection of Two Arrays II](https://leetcode.com/problems/intersection-of-two-arrays-ii/)
- **Difficulty:** Easy
- **Topics:** Arrays, Hash Map, Frequency Counting, Two Pointers
- **Language:** C++
- **Solved Date:** 2026-12-22 (Day 3 · 15 min)
- **Time Complexity:** `O(n log n + m log m + k^2)`
- **Space Complexity:** `O(log n + log m)`

## Approach

Sort both `nums1` and `nums2`, then walk through them simultaneously with two pointers `i` and `j`:
- If `nums1[i] == nums2[j]`, record the matching value in `res` and advance both pointers.
- If `nums1[i] < nums2[j]`, advance `i`.
- Otherwise, advance `j`.

## Complexity Analysis

- **Time:** `O(n log n + m log m + k^2)` where `k = min(n, m)` — sorting takes `O(n log n + m log m)`, and each `res.insert(res.begin(), ...)` shifts existing elements (`O(k^2)` total in the worst case when all elements match).
- **Space:** `O(log n + log m)` auxiliary — stack space used by `std::sort`, excluding the output vector `res`.

## Follow-up / Optimization Note

- Replacing `res.insert(res.begin(), nums1[i])` with `res.push_back(nums1[i])` makes the merge step `O(n + m)` (overall `O(n log n + m log m)`).
- A hash map frequency counter runs in `O(n + m)` average time and `O(min(n, m))` extra space without sorting.
