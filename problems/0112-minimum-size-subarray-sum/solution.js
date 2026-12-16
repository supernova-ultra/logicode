/**
 * @param {number} target
 * @param {number[]} nums
 * @return {number}
 */
var minSubArrayLen = function(target, nums) {
    const n = nums.length;
    let best = n + 1, l = 0, total = 0;
    for (let r = 0; r < n; r++) {
        total += nums[r];
        while (total >= target) {
            best = Math.min(best, r - l + 1);
            total -= nums[l++];
        }
    }
    return best <= n ? best : 0;
};
