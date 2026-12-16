/**
 * @param {number[]} nums
 * @return {number}
 */
var longestConsecutive = function(nums) {
    const s = new Set(nums);
    let best = 0;
    for (const x of s) {
        if (s.has(x - 1)) continue;
        let len = 1;
        while (s.has(x + len)) len++;
        best = Math.max(best, len);
    }
    return best;
};
