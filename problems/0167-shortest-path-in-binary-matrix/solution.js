/**
 * @param {number[][]} grid
 * @return {number}
 */
var shortestPathBinaryMatrix = function(grid) {
    const n = grid.length;
    if (grid[0][0] || grid[n - 1][n - 1]) return -1;
    const dist = new Int32Array(n * n);
    const queue = [0];
    dist[0] = 1;
    for (let h = 0; h < queue.length; h++) {
        const cell = queue[h], i = Math.floor(cell / n), j = cell % n;
        if (i === n - 1 && j === n - 1) return dist[cell];
        for (let x = i - 1; x <= i + 1; x++)
            for (let y = j - 1; y <= j + 1; y++)
                if (x >= 0 && y >= 0 && x < n && y < n && !grid[x][y] && !dist[x * n + y]) {
                    dist[x * n + y] = dist[cell] + 1;
                    queue.push(x * n + y);
                }
    }
    return -1;
};
