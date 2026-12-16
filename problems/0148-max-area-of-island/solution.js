/**
 * @param {number[][]} grid
 * @return {number}
 */
var maxAreaOfIsland = function(grid) {
    const m = grid.length, n = grid[0].length;
    let best = 0;
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j] !== 1) continue;
            grid[i][j] = 0;
            const stack = [[i, j]];
            let area = 0;
            while (stack.length) {
                const [r, c] = stack.pop();
                area++;
                for (const [x, y] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) {
                    if (x >= 0 && y >= 0 && x < m && y < n && grid[x][y] === 1) {
                        grid[x][y] = 0;
                        stack.push([x, y]);
                    }
                }
            }
            best = Math.max(best, area);
        }
    }
    return best;
};
