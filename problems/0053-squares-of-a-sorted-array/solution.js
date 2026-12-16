/**
 * @param {number[]} nums
 * @return {number[]}
 */
var sortedSquares = function(nums) {
    const n = nums.length;
    const res = new Array(n);
    let l = 0, r = n - 1;
    for (let pos = n - 1; pos >= 0; pos--) {
        if (Math.abs(nums[l]) > Math.abs(nums[r])) {
            res[pos] = nums[l] * nums[l];
            l++;
        } else {
            res[pos] = nums[r] * nums[r];
            r--;
        }
    }
    return res;
};
