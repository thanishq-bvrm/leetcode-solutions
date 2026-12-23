// 448. Find All Numbers Disappeared in an Array (Easy)
// LeetCode: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
// Solved: 2026-12-23 (Day 4 | 15 min)
// Time Complexity: O(n)
// Space Complexity: O(n)

class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) {
        vector<int> hash(nums.size() + 1, 0);
        vector<int> res;
        for(int i = 0; i < nums.size(); i++){
            hash[nums[i]]++;
        }
        for(int i = 1; i < hash.size(); i++){
            if(hash[i] == 0){
                res.push_back(i);
            }
        }
        return res;
    }
};
