// 136. Single Number (Easy)
// LeetCode: https://leetcode.com/problems/single-number/
// Solved: 2026-12-22 (Day 3 | 10 min)
// Time Complexity: O(n)
// Space Complexity: O(n)

class Solution {
public:
    int singleNumber(vector<int>& nums) {
        unordered_set<int> set;
        for(int i = 0; i < nums.size(); i++){
            if(!set.contains(nums[i])){
                set.insert(nums[i]);
            }
            else{
                set.erase(nums[i]);
            }
        }

        return *set.begin();
    }
};
