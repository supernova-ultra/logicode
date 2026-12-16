class Solution {
    int m, n;

    bool dfs(vector<vector<char>>& board, const string& word, int i, int j, size_t k) {
        if (k == word.size()) return true;
        if (i < 0 || j < 0 || i >= m || j >= n || board[i][j] != word[k]) return false;
        board[i][j] = '#';
        bool found = dfs(board, word, i + 1, j, k + 1) || dfs(board, word, i - 1, j, k + 1) ||
                     dfs(board, word, i, j + 1, k + 1) || dfs(board, word, i, j - 1, k + 1);
        board[i][j] = word[k];
        return found;
    }

public:
    bool exist(vector<vector<char>>& board, string word) {
        m = board.size();
        n = board[0].size();
        int have[128] = {0}, need[128] = {0};
        for (auto& row : board) for (char c : row) have[(int) c]++;
        for (char c : word) need[(int) c]++;
        for (int c = 0; c < 128; c++) if (need[c] > have[c]) return false;
        if (have[(int) word.back()] < have[(int) word[0]]) reverse(word.begin(), word.end());
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (dfs(board, word, i, j, 0)) return true;
            }
        }
        return false;
    }
};
