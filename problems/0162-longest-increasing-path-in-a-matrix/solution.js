/**
 * @param {number[][]} matrix
 * @return {number}
 */
var longestIncreasingPath = function(matrix) {
    const m = matrix.length, n = matrix[0].length;
    const order = Array.from({ length: m * n }, (_, k) => k);
    order.sort((a, b) => matrix[Math.floor(b / n)][b % n] - matrix[Math.floor(a / n)][a % n]);
    const best = new Int32Array(m * n);
    let answer = 1;
    for (const cell of order) {
        const i = Math.floor(cell / n), j = cell % n, v = matrix[i][j];
        let b = 1;
        for (const [x, y] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) {
            if (x >= 0 && y >= 0 && x < m && y < n && matrix[x][y] > v) b = Math.max(b, best[x * n + y] + 1);
        }
        best[cell] = b;
        answer = Math.max(answer, b);
    }
    return answer;
};
