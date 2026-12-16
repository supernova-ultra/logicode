class Solution {
public:
    int shortestPathBinaryMatrix(vector<vector<int>>& grid) {
        int n = grid.size();
        if (grid[0][0] || grid[n - 1][n - 1]) return -1;
        vector<vector<int>> dist(n, vector<int>(n, 0));
        queue<pair<int, int>> q;
        q.push({0, 0});
        dist[0][0] = 1;
        while (!q.empty()) {
            auto [i, j] = q.front();
            q.pop();
            if (i == n - 1 && j == n - 1) return dist[i][j];
            for (int x = i - 1; x <= i + 1; x++)
                for (int y = j - 1; y <= j + 1; y++)
                    if (x >= 0 && y >= 0 && x < n && y < n && !grid[x][y] && !dist[x][y]) {
                        dist[x][y] = dist[i][j] + 1;
                        q.push({x, y});
                    }
        }
        return -1;
    }
};
