/**
 * @param {character[][]} board
 * @return {boolean}
 */
var isValidSudoku = function(board) {
    const seen = new Set();
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            const d = board[i][j];
            if (d === '.') continue;
            const b = Math.floor(i / 3) * 3 + Math.floor(j / 3);
            const keys = [`r${i}${d}`, `c${j}${d}`, `b${b}${d}`];
            if (keys.some(k => seen.has(k))) return false;
            keys.forEach(k => seen.add(k));
        }
    }
    return true;
};
