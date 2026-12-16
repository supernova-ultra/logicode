/**
 * @param {number[]} nums
 * @return {boolean}
 */
var canPartition = function(nums) {
    const total = nums.reduce((a, b) => a + b, 0);
    if (total % 2 !== 0) return false;
    const target = total / 2;
    const can = new Uint8Array(target + 1);
    can[0] = 1;
    for (const x of nums) {
        for (let s = target; s >= x; s--) {
            if (can[s - x]) can[s] = 1;
        }
    }
    return can[target] === 1;
};
