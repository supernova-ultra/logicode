class Solution {
    int m, n;
    vector<vector<int>> memo;

    int dfs(const vector<vector<int>>& a, int i, int j) {
        if (memo[i][j]) return memo[i][j];
        static const int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
        int b = 1;
        for (int d = 0; d < 4; d++) {
            int x = i + dx[d], y = j + dy[d];
            if (x >= 0 && y >= 0 && x < m && y < n && a[x][y] > a[i][j]) b = max(b, dfs(a, x, y) + 1);
        }
        return memo[i][j] = b;
    }

public:
    int longestIncreasingPath(vector<vector<int>>& matrix) {
        m = matrix.size();
        n = matrix[0].size();
        memo.assign(m, vector<int>(n, 0));
        int answer = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++) answer = max(answer, dfs(matrix, i, j));
        return answer;
    }
};
