/**
 * @param {number} n
 * @return {number}
 */
var totalNQueens = function(n) {
    const cols = new Array(n).fill(false);
    const diag1 = new Array(2 * n).fill(false), diag2 = new Array(2 * n).fill(false);
    const place = (r) => {
        if (r === n) return 1;
        let count = 0;
        for (let c = 0; c < n; c++) {
            if (cols[c] || diag1[r - c + n - 1] || diag2[r + c]) continue;
            cols[c] = diag1[r - c + n - 1] = diag2[r + c] = true;
            count += place(r + 1);
            cols[c] = diag1[r - c + n - 1] = diag2[r + c] = false;
        }
        return count;
    };
    return place(0);
};
