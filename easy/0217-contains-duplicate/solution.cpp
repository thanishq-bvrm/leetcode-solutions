// 217. Contains Duplicate (Easy)
// LeetCode: https://leetcode.com/problems/contains-duplicate/
// Solved: 2026-12-14 (Day 1 | 15 min)
// Time Complexity: O(n)
// Space Complexity: O(n)

class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        unordered_set<int> s;
        for(int i = 0; i < nums.size(); i++){
            if(!s.contains(nums[i])){
                s.insert(nums[i]);
            }
            else{
                return true;
            }
        }
        return false;
    }
};
