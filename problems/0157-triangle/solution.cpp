class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        int n = triangle.size();
        vector<int> best = triangle[n - 1];
        for (int i = n - 2; i >= 0; i--)
            for (int j = 0; j <= i; j++) best[j] = triangle[i][j] + min(best[j], best[j + 1]);
        return best[0];
    }
};
