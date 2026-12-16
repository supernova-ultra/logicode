class Solution {
    int n;
    vector<bool> cols, diag1, diag2;

    int place(int r) {
        if (r == n) return 1;
        int count = 0;
        for (int c = 0; c < n; c++) {
            if (cols[c] || diag1[r - c + n - 1] || diag2[r + c]) continue;
            cols[c] = diag1[r - c + n - 1] = diag2[r + c] = true;
            count += place(r + 1);
            cols[c] = diag1[r - c + n - 1] = diag2[r + c] = false;
        }
        return count;
    }

public:
    int totalNQueens(int n) {
        this->n = n;
        cols.assign(n, false);
        diag1.assign(2 * n, false);
        diag2.assign(2 * n, false);
        return place(0);
    }
};
