/**
 * @param {character[][]} board
 * @param {string} word
 * @return {boolean}
 */
var exist = function(board, word) {
    const m = board.length, n = board[0].length;
    const have = new Map(), need = new Map();
    for (const row of board) for (const c of row) have.set(c, (have.get(c) || 0) + 1);
    for (const c of word) need.set(c, (need.get(c) || 0) + 1);
    for (const [c, k] of need) if ((have.get(c) || 0) < k) return false;
    if ((have.get(word[word.length - 1]) || 0) < (have.get(word[0]) || 0)) word = [...word].reverse().join('');
    const dfs = (i, j, k) => {
        if (k === word.length) return true;
        if (i < 0 || j < 0 || i >= m || j >= n || board[i][j] !== word[k]) return false;
        board[i][j] = '#';
        const found = dfs(i + 1, j, k + 1) || dfs(i - 1, j, k + 1) || dfs(i, j + 1, k + 1) || dfs(i, j - 1, k + 1);
        board[i][j] = word[k];
        return found;
    };
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (dfs(i, j, 0)) return true;
        }
    }
    return false;
};
