// 1672. Richest Customer Wealth (Easy)
// LeetCode: https://leetcode.com/problems/richest-customer-wealth/
// Solved: 2026-12-28 (Day 5 | 10 min)
// Time Complexity: O(m * n)
// Space Complexity: O(m)

class Solution {
public:
    int maximumWealth(vector<vector<int>>& accounts) {
        vector<int> sum;
        int s = 0;
        for(int i = 0 ; i < accounts.size(); i++){
            for(int j = 0; j < accounts[i].size(); j++){
                s = s + accounts[i][j];
            }
            sum.push_back(s);
            s = 0;
        }
        auto maxIt = max_element(sum.begin(), sum.end());
        return *maxIt;

    }
};
