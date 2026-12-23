// 121. Best Time to Buy and Sell Stock (Easy)
// LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
// Solved: 2026-12-14 (Day 1 | 20 min)
// Time Complexity: O(n)
// Space Complexity: O(1)

class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int minprice = prices[0];
        int maxprofit = 0;
        for(int i = 1; i < prices.size(); i++){
            int profit = prices[i] - minprice;
            if(profit > maxprofit){
                maxprofit = profit;
            }
            if(prices[i] < minprice){
                minprice = prices[i];
            }
        }
        return maxprofit;
    }
};
