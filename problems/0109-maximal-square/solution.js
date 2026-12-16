/**
 * @param {character[][]} matrix
 * @return {number}
 */
var maximalSquare = function(matrix) {
    const n = matrix[0].length;
    const side = new Array(n + 1).fill(0);
    let best = 0;
    for (const row of matrix) {
        let diag = 0;
        for (let j = 0; j < n; j++) {
            const up = side[j + 1];
            if (row[j] === '1') {
                side[j + 1] = 1 + Math.min(up, side[j], diag);
                best = Math.max(best, side[j + 1]);
            } else {
                side[j + 1] = 0;
            }
            diag = up;
        }
    }
    return best * best;
};
