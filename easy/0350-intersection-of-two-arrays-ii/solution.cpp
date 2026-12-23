// 350. Intersection of Two Arrays II (Easy)
// LeetCode: https://leetcode.com/problems/intersection-of-two-arrays-ii/
// Solved: 2026-12-22 (Day 3 | 15 min)
// Time Complexity: O(n log n + m log m + k^2)  (k = min(n, m))
// Space Complexity: O(log n + log m)

class Solution {
public:
    vector<int> intersect(vector<int>& nums1, vector<int>& nums2) {
        sort(nums1.begin(), nums1.end());
        sort(nums2.begin(), nums2.end());
        int i = 0;
        int j = 0;
        vector<int> res;
        while( i < nums1.size() &&j < nums2.size()){
            if(nums1[i] == nums2[j]){
                res.insert(res.begin(),nums1[i]);
                i++;
                j++;
            }
            else if(nums1[i] <= nums2[j]){
                i++;
            }
            else{
                j++;
            }
        }
        return res;
    }
};
