# 118. Pascal's Triangle

- **LeetCode:** [118. Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/)
- **Difficulty:** Easy
- **Topics:** Arrays, Math, Combinatorics, 2D DP
- **Language:** C++
- **Solved Date:** 2026-12-28 (Day 5)
- **Time Complexity:** `O(numRows^2)`
- **Space Complexity:** `O(1)`

## Approach

Build the triangle row by row (`res` of size `numRows`). For each row `i`, resize it to `i + 1` elements:
- Set the first and last entries (`j == 0 || j == i`) to `1`.
- Compute every interior entry as the sum of the two values directly above it: `res[i - 1][j - 1] + res[i - 1][j]`.

## Complexity Analysis

- **Time:** `O(numRows^2)` — fills `1 + 2 + ... + numRows = numRows * (numRows + 1) / 2` entries.
- **Space:** `O(1)` auxiliary — no extra storage beyond loop variables (excluding the returned triangle `res`, which stores `O(numRows^2)` values).
