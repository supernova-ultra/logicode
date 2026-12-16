/**
 * @param {number[][]} times
 * @param {number} n
 * @param {number} k
 * @return {number}
 */
var networkDelayTime = function(times, n, k) {
    const adj = Array.from({ length: n + 1 }, () => []);
    for (const [u, v, w] of times) adj[u].push([v, w]);
    const dist = new Array(n + 1).fill(Infinity);
    dist[k] = 0;
    const heap = new MinPriorityQueue((x) => x[0]);
    heap.enqueue([0, k]);
    while (heap.size() > 0) {
        const [d, u] = heap.dequeue();
        if (d > dist[u]) continue;
        for (const [v, w] of adj[u]) {
            if (d + w < dist[v]) {
                dist[v] = d + w;
                heap.enqueue([dist[v], v]);
            }
        }
    }
    let best = 0;
    for (let i = 1; i <= n; i++) {
        if (dist[i] === Infinity) return -1;
        best = Math.max(best, dist[i]);
    }
    return best;
};
