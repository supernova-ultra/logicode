/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var lengthOfLIS = function(nums, k) {
    let maxV = 0;
    for (const x of nums) if (x > maxV) maxV = x;
    let size = 1;
    while (size <= maxV) size *= 2;
    const tree = new Int32Array(2 * size);
    let best = 0;
    for (const x of nums) {
        let m = 0;
        for (let l = Math.max(0, x - k) + size, r = x + size; l < r; l >>= 1, r >>= 1) {
            if (l & 1) m = Math.max(m, tree[l++]);
            if (r & 1) m = Math.max(m, tree[--r]);
        }
        const cur = m + 1;
        if (cur > best) best = cur;
        for (let i = x + size; i > 0 && tree[i] < cur; i >>= 1) tree[i] = cur;
    }
    return best;
};
