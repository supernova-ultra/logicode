/**
 * @param {character[][]} board
 * @param {string[]} words
 * @return {string[]}
 */
var findWords = function(board, words) {
    const root = new Map();
    for (const w of words) {
        let node = root;
        for (const ch of w) {
            if (!node.has(ch)) node.set(ch, new Map());
            node = node.get(ch);
        }
        node.set('$', w);
    }
    const m = board.length, n = board[0].length, found = [];
    const dfs = (i, j, parent) => {
        const ch = board[i][j];
        const node = parent.get(ch);
        if (node.has('$')) {
            found.push(node.get('$'));
            node.delete('$');
        }
        board[i][j] = '#';
        for (const [x, y] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) {
            if (x >= 0 && y >= 0 && x < m && y < n && node.has(board[x][y])) dfs(x, y, node);
        }
        board[i][j] = ch;
        if (node.size === 0) parent.delete(ch);
    };
    for (let i = 0; i < m; i++)
        for (let j = 0; j < n; j++)
            if (root.has(board[i][j])) dfs(i, j, root);
    return found;
};
