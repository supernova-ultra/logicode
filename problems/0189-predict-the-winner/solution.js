/**
 * @param {number[]} nums
 * @return {boolean}
 */
var predictTheWinner = function(nums) {
    const n = nums.length;
    const dp = nums.slice();
    for (let l = n - 2; l >= 0; l--)
        for (let r = l + 1; r < n; r++)
            dp[r] = Math.max(nums[l] - dp[r], nums[r] - dp[r - 1]);
    return dp[n - 1] >= 0;
};
