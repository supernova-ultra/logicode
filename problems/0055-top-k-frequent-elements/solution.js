/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
var topKFrequent = function(nums, k) {
    const count = new Map();
    for (const v of nums) count.set(v, (count.get(v) || 0) + 1);
    const bucket = Array.from({ length: nums.length + 1 }, () => []);
    for (const [v, f] of count) bucket[f].push(v);
    const out = [];
    for (let f = nums.length; f > 0; f--) {
        for (const v of bucket[f]) {
            out.push(v);
            if (out.length === k) return out;
        }
    }
    return out;
};
