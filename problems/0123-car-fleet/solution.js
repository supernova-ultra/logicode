/**
 * @param {number} target
 * @param {number[]} position
 * @param {number[]} speed
 * @return {number}
 */
var carFleet = function(target, position, speed) {
    const order = position.map((_, i) => i).sort((a, b) => position[b] - position[a]);
    let fleets = 0, leadD = 0, leadS = 1;
    for (const i of order) {
        const d = target - position[i], s = speed[i];
        if (fleets === 0 || d * leadS > leadD * s) {   // products stay below 2^53
            fleets++;
            leadD = d;
            leadS = s;
        }
    }
    return fleets;
};
