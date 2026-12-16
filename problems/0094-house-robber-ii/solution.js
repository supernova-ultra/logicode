/**
 * @param {number[]} nums
 * @return {number}
 */
var rob = function(nums) {
    const n = nums.length;
    if (n === 1) return nums[0];
    const line = (lo, hi) => {
        let take = 0, skip = 0;
        for (let i = lo; i < hi; i++) {
            const t = skip + nums[i];
            skip = Math.max(take, skip);
            take = t;
        }
        return Math.max(take, skip);
    };
    return Math.max(line(0, n - 1), line(1, n));
};
