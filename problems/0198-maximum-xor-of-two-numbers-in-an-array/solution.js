/**
 * @param {number[]} nums
 * @return {number}
 */
var findMaximumXOR = function(nums) {
    const cap = nums.length * 31 + 1;
    const zero = new Int32Array(cap), one = new Int32Array(cap);
    let size = 1;
    for (const x of nums) {
        let node = 0;
        for (let b = 30; b >= 0; b--) {
            const kids = (x >> b) & 1 ? one : zero;
            if (!kids[node]) kids[node] = size++;
            node = kids[node];
        }
    }
    let best = 0;
    for (const x of nums) {
        let node = 0, cur = 0;
        for (let b = 30; b >= 0; b--) {
            const t = (x >> b) & 1;
            const other = t ? zero : one, same = t ? one : zero;
            if (other[node]) { cur |= 1 << b; node = other[node]; }
            else node = same[node];
        }
        if (cur > best) best = cur;
    }
    return best;
};
