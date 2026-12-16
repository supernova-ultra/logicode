class Solution {
    private int n, count;
    private boolean[] cols, diag1, diag2;

    public int totalNQueens(int n) {
        this.n = n;
        cols = new boolean[n];
        diag1 = new boolean[2 * n];
        diag2 = new boolean[2 * n];
        place(0);
        return count;
    }

    private void place(int r) {
        if (r == n) {
            count++;
            return;
        }
        for (int c = 0; c < n; c++) {
            if (cols[c] || diag1[r - c + n - 1] || diag2[r + c]) continue;
            cols[c] = diag1[r - c + n - 1] = diag2[r + c] = true;
            place(r + 1);
            cols[c] = diag1[r - c + n - 1] = diag2[r + c] = false;
        }
    }
}
