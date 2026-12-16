class Solution {
    private static class Node {
        Node[] next = new Node[26];
        String word;
        int children;
    }

    private char[][] board;
    private final List<String> found = new ArrayList<>();

    public String[] findWords(char[][] board, String[] words) {
        this.board = board;
        Node root = new Node();
        for (String w : words) {
            Node node = root;
            for (char ch : w.toCharArray()) {
                int c = ch - 'a';
                if (node.next[c] == null) {
                    node.next[c] = new Node();
                    node.children++;
                }
                node = node.next[c];
            }
            node.word = w;
        }
        for (int i = 0; i < board.length; i++)
            for (int j = 0; j < board[0].length; j++)
                if (root.next[board[i][j] - 'a'] != null) dfs(i, j, root);
        return found.toArray(new String[0]);
    }

    private void dfs(int i, int j, Node parent) {
        char ch = board[i][j];
        Node node = parent.next[ch - 'a'];
        if (node.word != null) {
            found.add(node.word);
            node.word = null;
        }
        board[i][j] = '#';
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int[] d : dirs) {
            int x = i + d[0], y = j + d[1];
            if (x >= 0 && y >= 0 && x < board.length && y < board[0].length && board[x][y] != '#'
                    && node.next[board[x][y] - 'a'] != null) dfs(x, y, node);
        }
        board[i][j] = ch;
        if (node.children == 0 && node.word == null) {
            parent.next[ch - 'a'] = null;
            parent.children--;
        }
    }
}
