# 121. Best Time to Buy and Sell Stock

- **LeetCode:** [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- **Difficulty:** Easy
- **Topics:** Arrays, Greedy, Sliding Window, 1D DP
- **Language:** C++
- **Solved Date:** 2026-12-14 (Day 1 · 20 min)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`

## Approach

Track the lowest price seen so far (`minprice`) and the best profit achievable (`maxprofit`). At each day `i`, compute the potential profit `prices[i] - minprice`, update `maxprofit` if it improves, and update `minprice` if today's price is lower.

## Complexity Analysis

- **Time:** `O(n)` — single pass over `prices`.
- **Space:** `O(1)` — uses only constant extra variables.

## Edge Cases

- If prices strictly decrease, `maxprofit` stays `0` (no transaction made).
- Relies on LeetCode's constraint that `prices` is non-empty (`prices.size() >= 1`).
