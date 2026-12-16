/**
 * @param {number[][]} intervals
 * @return {number}
 */
var minMeetingRooms = function(intervals) {
    // Sweep over events: +1 at a start, -1 at an end; ends sort before starts at the same time.
    const events = [];
    for (const [s, e] of intervals) events.push([s, 1], [e, -1]);
    events.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    let busy = 0, best = 0;
    for (const [, d] of events) {
        busy += d;
        best = Math.max(best, busy);
    }
    return best;
};
