class Solution {
public:
    int maximalSquare(vector<vector<char>>& matrix) {
        int n = matrix[0].size(), best = 0;
        vector<int> side(n + 1, 0);
        for (auto& row : matrix) {
            int diag = 0;
            for (int j = 0; j < n; j++) {
                int up = side[j + 1];
                if (row[j] == '1') {
                    side[j + 1] = 1 + min({up, side[j], diag});
                    best = max(best, side[j + 1]);
                } else {
                    side[j + 1] = 0;
                }
                diag = up;
            }
        }
        return best * best;
    }
};
