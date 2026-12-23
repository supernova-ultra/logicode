/**
 * @param {number[]} nums1
 * @param {number[]} nums2
 * @return {number[]}
 */
var intersection = function(nums1, nums2) {
    const seen = new Set(nums1);
    const result = [];
    for (const x of nums2) {
        if (seen.delete(x)) result.push(x);   // true only the first time
    }
    return result;
};
