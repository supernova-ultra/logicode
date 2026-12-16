/**
 * @param {number[][]} matrix
 * @return {number}
 */
var minFallingPathSum = function(matrix) {
    const n = matrix.length;
    let prev = matrix[0].slice();
    for (let r = 1; r < n; r++) {
        const cur = new Array(n);
        for (let c = 0; c < n; c++) {
            let best = prev[c];
            if (c > 0) best = Math.min(best, prev[c - 1]);
            if (c + 1 < n) best = Math.min(best, prev[c + 1]);
            cur[c] = matrix[r][c] + best;
        }
        prev = cur;
    }
    return Math.min(...prev);
};
