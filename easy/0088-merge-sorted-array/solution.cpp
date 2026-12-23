// 88. Merge Sorted Array (Easy)
// LeetCode: https://leetcode.com/problems/merge-sorted-array/
// Solved: 2026-12-21 (Day 2 | 15 min)
// Time Complexity: O((m + n) log(m + n))
// Space Complexity: O(log(m + n))

class Solution {
public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        for(int i = 0; i < n; i++){
            nums1[m+i] = nums2[i]; 
        }
        sort(nums1.begin(), nums1.end());

    }
};
