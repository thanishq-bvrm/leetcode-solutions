// 283. Move Zeroes (Easy)
// LeetCode: https://leetcode.com/problems/move-zeroes/
// Solved: 2026-12-21 (Day 2 | 15 min)
// Time Complexity: O(n^2)
// Space Complexity: O(n)

class Solution {
public:
    void moveZeroes(vector<int>& nums) {
      int count = 0;
      int n = nums.size();
      for(int i = 0; i < n; i++){
        if(nums[i] == 0){
            count++;
        }
      }
      for(int i =0; i < count; i++){
        nums.push_back(0);
      }
      for(int i = n - 1; i >= 0; i--){
        if(nums[i] == 0){
            nums.erase(nums.begin() + i);
        }
      }

    }
};
