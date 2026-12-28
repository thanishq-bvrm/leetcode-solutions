// 118. Pascal's Triangle (Easy)
// LeetCode: https://leetcode.com/problems/pascals-triangle/
// Solved: 2026-12-28 (Day 5)
// Time Complexity: O(numRows^2)
// Space Complexity: O(1)

class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> res(numRows);
        for(int i = 0; i < numRows; i++){
            res[i].resize(i+1);
            for(int j = 0; j < i + 1; j++){
                if(j == 0 || j == i){
                    res[i][j] = 1;
                }
                else{
                    res[i][j] = res[i-1][j-1] + res[i-1][j];
                }
            }
        }
        return res;
    }
};
