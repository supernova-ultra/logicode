/**
 * @param {number} n
 * @param {number[][]} relations
 * @return {number}
 */
var minimumSemesters = function(n, relations) {
    const out = Array.from({ length: n + 1 }, () => []);
    const indeg = new Int32Array(n + 1);
    for (const [a, b] of relations) {
        out[a].push(b);
        indeg[b]++;
    }
    let layer = [];
    for (let v = 1; v <= n; v++) if (indeg[v] === 0) layer.push(v);
    let taken = 0, semesters = 0;
    while (layer.length) {
        semesters++;
        taken += layer.length;
        const next = [];
        for (const u of layer)
            for (const v of out[u])
                if (--indeg[v] === 0) next.push(v);
        layer = next;
    }
    return taken === n ? semesters : -1;
};
