/**
 * @param {number[]} nums
 * @return {number}
 */
var findMax = function(nums) {
    let best = nums[0];
    for (const x of nums) {
        if (x > best) {
            best = x;
        }
    }
    return best;
};
