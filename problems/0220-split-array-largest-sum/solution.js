/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var splitArray = function(nums, k) {
    const parts = (limit) => {
        let count = 1, cur = 0;
        for (const x of nums) {
            if (cur + x > limit) {
                count++;
                cur = 0;
            }
            cur += x;
        }
        return count;
    };
    let lo = Math.max(...nums), hi = nums.reduce((a, b) => a + b, 0);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (parts(mid) <= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
};
