// 66. Plus One (Easy)
// LeetCode: https://leetcode.com/problems/plus-one/
// Solved: 2026-12-21 (Day 2 | 10 min)
// Time Complexity: O(n)
// Space Complexity: O(1)

class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        for(int i = digits.size()-1; i >= 0; i--){
            if(digits[i] < 9){
                digits[i]++;
                return digits;
            }
            if(digits[i] == 9){
                digits[i] = 0;
            }
        }
        digits.insert(digits.begin(),1);
        return digits;
    }
};
