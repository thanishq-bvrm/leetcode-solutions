// 1. Two Sum (Easy)
// LeetCode: https://leetcode.com/problems/two-sum/
// Solved: 2026-12-14 (Day 1 | 15 min)
// Time Complexity: O(n^2)
// Space Complexity: O(1)

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int i;int j;
        for( i = 0; i < nums.size(); i++){
            int y = target-nums[i];
            j = 0;
            while(j < nums.size()){
                if(nums[j] == y && i != j){
                    return {i,j};
                }
                else{
                    j++;
                }
            }
            
        }
        return {};
    }
};
