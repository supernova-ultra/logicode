/**
 * @param {number[]} nums
 * @param {number} k
 * @return {boolean}
 */
var checkSubarraySum = function(nums, k) {
    const first = new Map([[0, 0]]);
    let r = 0;
    for (let j = 1; j <= nums.length; j++) {
        r = (r + nums[j - 1]) % k;
        if (first.has(r)) {
            if (j - first.get(r) >= 2) return true;
        } else {
            first.set(r, j);
        }
    }
    return false;
};
