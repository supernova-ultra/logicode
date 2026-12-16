/**
 * @param {number[][]} graph
 * @return {number[]}
 */
var eventualSafeNodes = function(graph) {
    const n = graph.length;
    const rev = Array.from({ length: n }, () => []);
    const out = new Array(n);
    for (let i = 0; i < n; i++) {
        out[i] = graph[i].length;
        for (const j of graph[i]) rev[j].push(i);
    }
    const queue = [];
    for (let i = 0; i < n; i++) if (out[i] === 0) queue.push(i);
    const safe = new Array(n).fill(false);
    for (let h = 0; h < queue.length; h++) {
        const j = queue[h];
        safe[j] = true;
        for (const i of rev[j]) if (--out[i] === 0) queue.push(i);
    }
    const res = [];
    for (let i = 0; i < n; i++) if (safe[i]) res.push(i);
    return res;
};
