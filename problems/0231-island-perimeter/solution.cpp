class Solution {
public:
    int islandPerimeter(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size(), result = 0;
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (!grid[r][c]) continue;
                for (int k = 0; k < 4; k++) {
                    int x = r + dr[k], y = c + dc[k];
                    if (x < 0 || x >= m || y < 0 || y >= n || !grid[x][y]) result++;   // water on that side
                }
            }
        }
        return result;
    }
};
