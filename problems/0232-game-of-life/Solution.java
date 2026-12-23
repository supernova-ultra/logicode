class Solution {
    public int[][] gameOfLife(int[][] board) {
        int m = board.length, n = board[0].length;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int k = -(board[r][c] & 1);
                for (int x = Math.max(r - 1, 0); x <= Math.min(r + 1, m - 1); x++) {
                    for (int y = Math.max(c - 1, 0); y <= Math.min(c + 1, n - 1); y++) {
                        k += board[x][y] & 1;       // bit 0 is the old state
                    }
                }
                if (k == 3 || (k == 2 && (board[r][c] & 1) == 1)) board[r][c] |= 2;   // bit 1 is the new one
            }
        }
        for (int[] row : board) {
            for (int c = 0; c < n; c++) row[c] >>= 1;
        }
        return board;
    }
}
