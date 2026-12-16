/**
 * @param {number[][]} grid
 * @return {number}
 */
var swimInWater = function(grid) {
    // Binary search on the answer t, checking with BFS whether the end is reachable through cells <= t.
    const n = grid.length;
    const canReach = t => {
        if (grid[0][0] > t) return false;
        const seen = new Uint8Array(n * n);
        const queue = [0];
        seen[0] = 1;
        for (let q = 0; q < queue.length; q++) {
            const i = Math.floor(queue[q] / n), j = queue[q] % n;
            if (i === n - 1 && j === n - 1) return true;
            for (const [x, y] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) {
                if (x >= 0 && y >= 0 && x < n && y < n && !seen[x * n + y] && grid[x][y] <= t) {
                    seen[x * n + y] = 1;
                    queue.push(x * n + y);
                }
            }
        }
        return false;
    };
    let lo = 0, hi = n * n - 1;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (canReach(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
};
