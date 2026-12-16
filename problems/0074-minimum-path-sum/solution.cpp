class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        int n = grid[0].size();
        vector<int> row(n, 0);
        for (size_t i = 0; i < grid.size(); i++) {
            for (int j = 0; j < n; j++) {
                int v = grid[i][j];
                if (i == 0 && j == 0) row[j] = v;
                else if (i == 0) row[j] = row[j - 1] + v;
                else if (j == 0) row[j] += v;
                else row[j] = min(row[j], row[j - 1]) + v;
            }
        }
        return row[n - 1];
    }
};
