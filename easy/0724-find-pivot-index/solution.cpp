// 724. Find Pivot Index (Easy)
// LeetCode: https://leetcode.com/problems/find-pivot-index/
// Solved: 2026-12-29 (Day 6 | 15 min)
// Time Complexity: O(n^2)
// Space Complexity: O(n)

class Solution {
public:
    int pivotIndex(vector<int>& nums) {
        vector<int> sumleft(nums.size(), 0);
        vector<int> sumright(nums.size(), 0);
        for(int i = 0; i < nums.size(); i++){
            sumleft[i] = accumulate(nums.begin(), nums.begin()+i, 0);
            sumright[i] = accumulate(nums.begin()+i+1, nums.end(), 0);
        }
        for(int i = 0; i < nums.size(); i++){
            if(sumleft[i] == sumright[i]){
                return i;
            }
        }
        return -1;
    }
};
