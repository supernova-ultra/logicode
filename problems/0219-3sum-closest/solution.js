/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number}
 */
var threeSumClosest = function(nums, target) {
    nums.sort((a, b) => a - b);
    let best = nums[0] + nums[1] + nums[2];
    for (let i = 0; i < nums.length - 2; i++) {
        let l = i + 1, r = nums.length - 1;
        while (l < r) {
            const s = nums[i] + nums[l] + nums[r];
            if (s === target) return s;
            const d = Math.abs(s - target), bd = Math.abs(best - target);
            if (d < bd || (d === bd && s < best)) best = s;
            if (s < target) l++;
            else r--;
        }
    }
    return best;
};
