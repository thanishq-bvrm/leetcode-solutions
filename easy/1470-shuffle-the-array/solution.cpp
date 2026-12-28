// 1470. Shuffle the Array (Easy)
// LeetCode: https://leetcode.com/problems/shuffle-the-array/
// Solved: 2026-12-28 (Day 5 | 10 min)
// Time Complexity: O(n)
// Space Complexity: O(n)

class Solution {
public:
    vector<int> shuffle(vector<int>& nums, int n) {
        vector<int> first(nums.begin(), nums.begin()+n);
        vector<int> second(nums.begin()+n, nums.end());
        vector<int> res;
        for(int i = 0; i < n; i++){
            res.push_back(first[i]);
            res.push_back(second[i]);
        }
        return res;
    }
};
