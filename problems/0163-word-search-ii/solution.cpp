class Solution {
    struct Node {
        int next[26];
        int word = -1, children = 0;
        Node() { fill(next, next + 26, -1); }
    };

    vector<Node> trie;
    vector<string> found;
    int m, n;

    void dfs(vector<vector<char>>& board, const vector<string>& words, int i, int j, int parent) {
        char ch = board[i][j];
        int node = trie[parent].next[ch - 'a'];
        if (trie[node].word >= 0) {
            found.push_back(words[trie[node].word]);
            trie[node].word = -1;
        }
        board[i][j] = '#';
        static const int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
        for (int d = 0; d < 4; d++) {
            int x = i + dx[d], y = j + dy[d];
            if (x >= 0 && y >= 0 && x < m && y < n && board[x][y] != '#' && trie[node].next[board[x][y] - 'a'] >= 0)
                dfs(board, words, x, y, node);
        }
        board[i][j] = ch;
        if (trie[node].children == 0 && trie[node].word < 0) {
            trie[parent].next[ch - 'a'] = -1;
            trie[parent].children--;
        }
    }

public:
    vector<string> findWords(vector<vector<char>>& board, vector<string>& words) {
        trie.assign(1, Node());
        for (int w = 0; w < (int) words.size(); w++) {
            int node = 0;
            for (char ch : words[w]) {
                int c = ch - 'a';
                if (trie[node].next[c] < 0) {
                    trie[node].next[c] = trie.size();
                    trie[node].children++;
                    trie.push_back(Node());
                }
                node = trie[node].next[c];
            }
            trie[node].word = w;
        }
        m = board.size();
        n = board[0].size();
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (trie[0].next[board[i][j] - 'a'] >= 0) dfs(board, words, i, j, 0);
        return found;
    }
};
