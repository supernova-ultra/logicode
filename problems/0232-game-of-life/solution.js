/**
 * @param {number[][]} board
 * @return {number[][]}
 */
var gameOfLife = function(board) {
    const m = board.length, n = board[0].length;
    return board.map((row, r) => row.map((alive, c) => {
        let k = -alive;                             // the cell itself is not its neighbour
        for (let x = Math.max(r - 1, 0); x <= Math.min(r + 1, m - 1); x++) {
            for (let y = Math.max(c - 1, 0); y <= Math.min(c + 1, n - 1); y++) k += board[x][y];
        }
        return k === 3 || (k === 2 && alive === 1) ? 1 : 0;
    }));
};
