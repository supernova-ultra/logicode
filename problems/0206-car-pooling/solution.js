/**
 * @param {number[][]} trips
 * @param {number} capacity
 * @return {boolean}
 */
var carPooling = function(trips, capacity) {
    const events = [];
    for (const [p, a, b] of trips) {
        events.push([a, p]);
        events.push([b, -p]);
    }
    events.sort((x, y) => x[0] - y[0] || x[1] - y[1]);
    let load = 0;
    for (const [, change] of events) {
        load += change;
        if (load > capacity) return false;
    }
    return true;
};
