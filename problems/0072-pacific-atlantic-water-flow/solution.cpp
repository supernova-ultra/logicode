class Solution {
    int m, n;

    vector<vector<char>> climb(vector<vector<int>>& h, vector<pair<int, int>> starts) {
        vector<vector<char>> seen(m, vector<char>(n, 0));
        queue<pair<int, int>> q;
        for (auto [r, c] : starts) {
            if (!seen[r][c]) {
                seen[r][c] = 1;
                q.push({r, c});
            }
        }
        int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
        while (!q.empty()) {
            auto [r, c] = q.front();
            q.pop();
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr >= 0 && nc >= 0 && nr < m && nc < n && !seen[nr][nc] && h[nr][nc] >= h[r][c]) {
                    seen[nr][nc] = 1;
                    q.push({nr, nc});
                }
            }
        }
        return seen;
    }

public:
    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) {
        m = heights.size();
        n = heights[0].size();
        vector<pair<int, int>> ps, as;
        for (int c = 0; c < n; c++) {
            ps.push_back({0, c});
            as.push_back({m - 1, c});
        }
        for (int r = 0; r < m; r++) {
            ps.push_back({r, 0});
            as.push_back({r, n - 1});
        }
        auto pac = climb(heights, ps), atl = climb(heights, as);
        vector<vector<int>> out;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (pac[r][c] && atl[r][c]) out.push_back({r, c});
            }
        }
        return out;
    }
};
