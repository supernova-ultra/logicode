/**
 * @param {number[]} nums
 * @return {number[]}
 */
var countSmaller = function(nums) {
    const OFFSET = 10001, M = 20001;
    const tree = new Int32Array(M + 1);
    const res = new Array(nums.length);
    for (let i = nums.length - 1; i >= 0; i--) {
        let s = 0;
        for (let j = nums[i] + OFFSET - 1; j > 0; j -= j & -j) s += tree[j];
        res[i] = s;
        for (let j = nums[i] + OFFSET; j <= M; j += j & -j) tree[j]++;
    }
    return res;
};
