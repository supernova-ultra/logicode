/**
 * @param {number[][]} grid
 * @return {number}
 */
var orangesRotting = function(grid) {
    const m = grid.length, n = grid[0].length;
    let queue = [];
    let fresh = 0;
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j] === 2) queue.push([i, j]);
            else if (grid[i][j] === 1) fresh++;
        }
    }
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    let minutes = 0;
    while (queue.length > 0 && fresh > 0) {
        const next = [];
        for (const [i, j] of queue) {
            for (const [dx, dy] of dirs) {
                const x = i + dx, y = j + dy;
                if (x >= 0 && x < m && y >= 0 && y < n && grid[x][y] === 1) {
                    grid[x][y] = 2;
                    fresh--;
                    next.push([x, y]);
                }
            }
        }
        queue = next;
        minutes++;
    }
    return fresh === 0 ? minutes : -1;
};
