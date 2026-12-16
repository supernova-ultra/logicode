class Solution {
    private char[][] board;
    private char[] word;
    private int m, n;

    public boolean exist(char[][] board, String word) {
        this.board = board;
        m = board.length;
        n = board[0].length;
        int[] have = new int[128], need = new int[128];
        for (char[] row : board) for (char c : row) have[c]++;
        for (char c : word.toCharArray()) need[c]++;
        for (int c = 0; c < 128; c++) if (need[c] > have[c]) return false;
        if (have[word.charAt(word.length() - 1)] < have[word.charAt(0)]) {
            word = new StringBuilder(word).reverse().toString();
        }
        this.word = word.toCharArray();
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (dfs(i, j, 0)) return true;
            }
        }
        return false;
    }

    private boolean dfs(int i, int j, int k) {
        if (k == word.length) return true;
        if (i < 0 || j < 0 || i >= m || j >= n || board[i][j] != word[k]) return false;
        board[i][j] = '#';
        boolean found = dfs(i + 1, j, k + 1) || dfs(i - 1, j, k + 1) || dfs(i, j + 1, k + 1) || dfs(i, j - 1, k + 1);
        board[i][j] = word[k];
        return found;
    }
}
