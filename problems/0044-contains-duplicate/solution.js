/**
 * @param {number[]} nums
 * @return {boolean}
 */
var containsDuplicate = function(nums) {
    const seen = new Set();
    for (const v of nums) {
        if (seen.has(v)) return true;
        seen.add(v);
    }
    return false;
};
