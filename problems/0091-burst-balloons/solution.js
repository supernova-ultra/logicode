/**
 * @param {number[]} nums
 * @return {number}
 */
var maxCoins = function(nums) {
    const a = [1, ...nums, 1];
    const n = a.length;
    const dp = Array.from({length: n}, () => new Int32Array(n));
    for (let len = 2; len < n; len++) {
        for (let l = 0; l + len < n; l++) {
            const r = l + len;
            let best = 0;
            for (let k = l + 1; k < r; k++) best = Math.max(best, dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]);
            dp[l][r] = best;
        }
    }
    return dp[0][n - 1];
};
