/**
 * @param {number} n
 * @param {number[][]} roads
 * @return {number}
 */
var countPaths = function(n, roads) {
    // n <= 200: an O(n²) Dijkstra without a heap is simple and fast.
    const MOD = 1000000007;
    const adj = Array.from({ length: n }, () => []);
    for (const [u, v, t] of roads) {
        adj[u].push([v, t]);
        adj[v].push([u, t]);
    }
    const dist = new Array(n).fill(Infinity), ways = new Array(n).fill(0), done = new Array(n).fill(false);
    dist[0] = 0;
    ways[0] = 1;
    for (let step = 0; step < n; step++) {
        let u = -1;
        for (let v = 0; v < n; v++) if (!done[v] && (u === -1 || dist[v] < dist[u])) u = v;
        if (dist[u] === Infinity) break;
        done[u] = true;
        for (const [v, t] of adj[u]) {
            const nd = dist[u] + t;
            if (nd < dist[v]) { dist[v] = nd; ways[v] = ways[u]; }
            else if (nd === dist[v]) ways[v] = (ways[v] + ways[u]) % MOD;
        }
    }
    return ways[n - 1];
};
