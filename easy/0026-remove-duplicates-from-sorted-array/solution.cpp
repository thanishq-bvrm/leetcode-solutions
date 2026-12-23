// 26. Remove Duplicates from Sorted Array (Easy)
// LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
// Solved: 2026-12-14 (Day 1 | 15 min)
// Time Complexity: O(n)
// Space Complexity: O(1)

class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        int i = 0;
        for(int j = 1; j < nums.size(); j++){
            if(nums[i] != nums[j]){
                i++;
                nums[i] = nums[j];
            }
        }
        return i+1;
    }
};
