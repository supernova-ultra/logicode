class Solution {
public:
    int swimInWater(vector<vector<int>>& grid) {
        int n = grid.size(), best = 0;
        vector<vector<bool>> seen(n, vector<bool>(n, false));
        priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> pq;
        pq.push({grid[0][0], 0, 0});
        seen[0][0] = true;
        int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
        while (!pq.empty()) {
            auto [h, i, j] = pq.top();
            pq.pop();
            best = max(best, h);
            if (i == n - 1 && j == n - 1) return best;
            for (int k = 0; k < 4; k++) {
                int x = i + dx[k], y = j + dy[k];
                if (x >= 0 && y >= 0 && x < n && y < n && !seen[x][y]) {
                    seen[x][y] = true;
                    pq.push({grid[x][y], x, y});
                }
            }
        }
        return best;
    }
};
