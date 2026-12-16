/**
 * @param {number[][]} points
 * @return {number}
 */
var minCostConnectPoints = function(points) {
    const n = points.length;
    const dist = new Array(n).fill(Infinity);
    const inTree = new Uint8Array(n);
    dist[0] = 0;
    let total = 0;
    for (let it = 0; it < n; it++) {
        let u = -1;
        for (let v = 0; v < n; v++) if (!inTree[v] && (u === -1 || dist[v] < dist[u])) u = v;
        inTree[u] = 1;
        total += dist[u];
        const [ux, uy] = points[u];
        for (let v = 0; v < n; v++) {
            if (inTree[v]) continue;
            const d = Math.abs(ux - points[v][0]) + Math.abs(uy - points[v][1]);
            if (d < dist[v]) dist[v] = d;
        }
    }
    return total;
};
