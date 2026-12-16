class Solution {
    public void solve(char[][] board) {
        int m = board.length, n = board[0].length;
        ArrayDeque<int[]> q = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if ((r == 0 || r == m - 1 || c == 0 || c == n - 1) && board[r][c] == 'O') {
                    board[r][c] = '#';
                    q.add(new int[]{r, c});
                }
            }
        }
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (!q.isEmpty()) {
            int[] p = q.poll();
            for (int k = 0; k < 4; k++) {
                int nr = p[0] + dr[k], nc = p[1] + dc[k];
                if (nr >= 0 && nc >= 0 && nr < m && nc < n && board[nr][nc] == 'O') {
                    board[nr][nc] = '#';
                    q.add(new int[]{nr, nc});
                }
            }
        }
        for (char[] row : board) {
            for (int c = 0; c < n; c++) row[c] = row[c] == '#' ? 'O' : 'X';
        }
    }
}
