/**
 * @param {string[]} deadends
 * @param {string} target
 * @return {number}
 */
var openLock = function(deadends, target) {
    const dist = new Int32Array(10000).fill(-1);
    const blocked = new Uint8Array(10000);
    for (const d of deadends) blocked[Number(d)] = 1;
    if (blocked[0]) return -1;
    const goal = Number(target);
    const queue = [0];
    dist[0] = 0;
    for (let h = 0; h < queue.length; h++) {
        const s = queue[h];
        if (s === goal) return dist[s];
        for (const p of [1000, 100, 10, 1]) {
            const digit = Math.floor(s / p) % 10;
            for (const nd of [(digit + 1) % 10, (digit + 9) % 10]) {
                const next = s + (nd - digit) * p;
                if (!blocked[next] && dist[next] < 0) {
                    dist[next] = dist[s] + 1;
                    queue.push(next);
                }
            }
        }
    }
    return -1;
};
