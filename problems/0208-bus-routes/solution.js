/**
 * @param {number[][]} routes
 * @param {number} source
 * @param {number} target
 * @return {number}
 */
var numBusesToDestination = function(routes, source, target) {
    if (source === target) return 0;
    const busesAt = new Map();
    routes.forEach((route, b) => {
        for (const stop of route) {
            if (!busesAt.has(stop)) busesAt.set(stop, []);
            busesAt.get(stop).push(b);
        }
    });
    const dist = new Int32Array(routes.length);
    const queue = [];
    for (const b of busesAt.get(source) || []) {
        dist[b] = 1;
        queue.push(b);
    }
    const seenStop = new Set([source]);
    for (let head = 0; head < queue.length; head++) {
        const b = queue[head];
        for (const stop of routes[b]) {
            if (stop === target) return dist[b];
            if (seenStop.has(stop)) continue;
            seenStop.add(stop);
            for (const nb of busesAt.get(stop)) {
                if (!dist[nb]) {
                    dist[nb] = dist[b] + 1;
                    queue.push(nb);
                }
            }
        }
    }
    return -1;
};
