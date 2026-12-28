// 1480. Running Sum of 1d Array (Easy)
// LeetCode: https://leetcode.com/problems/running-sum-of-1d-array/
// Solved: 2026-12-28 (Day 5 | 10 min)
// Time Complexity: O(n)
// Space Complexity: O(1)

class Solution {
public:
    vector<int> runningSum(vector<int>& nums) {
        int sum = 0;
        vector<int> res(nums.size());
        for(int i = 0; i < nums.size(); i++){
            sum = sum + nums[i];
            res[i] = sum;
        }
        return res;
    }
};
