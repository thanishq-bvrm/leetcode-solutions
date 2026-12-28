# 1672. Richest Customer Wealth

- **LeetCode:** [1672. Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/)
- **Difficulty:** Easy
- **Topics:** Arrays, 2D Matrix
- **Language:** C++
- **Solved Date:** 2026-12-28 (Day 5 · 10 min)
- **Time Complexity:** `O(m * n)`
- **Space Complexity:** `O(m)`

## Approach

Iterate through each customer's row in `accounts`, sum all their bank balances into `s`, and append each customer's total wealth to `sum`. Finally, return the maximum value using `std::max_element`.

## Complexity Analysis

- **Time:** `O(m * n)` — visits every cell across `m` customers and `n` banks once, followed by an `O(m)` max scan.
- **Space:** `O(m)` — stores the total wealth of each of the `m` customers in `sum`.

## Follow-up / Optimization Note

- Tracking a single `maxWealth` variable updated after each row reduces extra space to `O(1)`.
