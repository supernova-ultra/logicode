class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size(), best = 0;
        int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
        vector<pair<int, int>> stack;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] != 1) continue;
                grid[i][j] = 0;
                stack.push_back({i, j});
                int area = 0;
                while (!stack.empty()) {
                    auto [r, c] = stack.back();
                    stack.pop_back();
                    area++;
                    for (int d = 0; d < 4; d++) {
                        int x = r + dx[d], y = c + dy[d];
                        if (x >= 0 && y >= 0 && x < m && y < n && grid[x][y] == 1) {
                            grid[x][y] = 0;
                            stack.push_back({x, y});
                        }
                    }
                }
                best = max(best, area);
            }
        }
        return best;
    }
};
