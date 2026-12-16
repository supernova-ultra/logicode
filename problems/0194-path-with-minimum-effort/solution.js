/**
 * @param {number[][]} heights
 * @return {number}
 */
var minimumEffortPath = function(heights) {
    // Union–find over the edges sorted by weight (Kruskal).
    const R = heights.length, C = heights[0].length, n = R * C;
    if (n === 1) return 0;
    const edges = [];
    for (let r = 0; r < R; r++)
        for (let c = 0; c < C; c++) {
            const u = r * C + c;
            if (c + 1 < C) edges.push([Math.abs(heights[r][c] - heights[r][c + 1]), u, u + 1]);
            if (r + 1 < R) edges.push([Math.abs(heights[r][c] - heights[r + 1][c]), u, u + C]);
        }
    edges.sort((a, b) => a[0] - b[0]);
    const parent = Array.from({ length: n }, (_, i) => i);
    const find = (x) => {
        while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    };
    for (const [w, a, b] of edges) {
        parent[find(a)] = find(b);
        if (find(0) === find(n - 1)) return w;
    }
    return 0;
};
