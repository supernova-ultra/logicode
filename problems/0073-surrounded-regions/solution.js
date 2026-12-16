/**
 * @param {character[][]} board
 * @return {void} Do not return anything, modify board in-place instead.
 */
var solve = function(board) {
    const m = board.length, n = board[0].length;
    const q = [];
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if ((r === 0 || r === m - 1 || c === 0 || c === n - 1) && board[r][c] === 'O') {
                board[r][c] = '#';
                q.push([r, c]);
            }
        }
    }
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    for (let head = 0; head < q.length; head++) {
        const [r, c] = q[head];
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc;
            if (nr >= 0 && nc >= 0 && nr < m && nc < n && board[nr][nc] === 'O') {
                board[nr][nc] = '#';
                q.push([nr, nc]);
            }
        }
    }
    for (const row of board) {
        for (let c = 0; c < n; c++) row[c] = row[c] === '#' ? 'O' : 'X';
    }
};
