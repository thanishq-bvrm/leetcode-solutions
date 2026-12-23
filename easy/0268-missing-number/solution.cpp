// 268. Missing Number (Easy)
// LeetCode: https://leetcode.com/problems/missing-number/
// Solved: 2026-12-22 (Day 3 | 15 min)
// Time Complexity: O(n)
// Space Complexity: O(1)

class Solution {
public:
    int missingNumber(vector<int>& nums) {
        int sum = 0;
        for(int i = 0; i < nums.size(); i++){
            sum = sum + nums[i];
        }
        int n = nums.size();
        int sum1 = (n*(n+1))/2;
        int x = sum1 - sum;
        if(x == 0){
            return 0;
        }
        return x;
    }
};
