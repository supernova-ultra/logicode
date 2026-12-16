/**
 * @param {number[]} nums
 * @return {number[]}
 */
var nextGreaterElements = function(nums) {
    const n = nums.length;
    const ans = new Array(n).fill(-1);
    const stack = [];
    for (let j = 0; j < 2 * n; j++) {
        const x = nums[j % n];
        while (stack.length && nums[stack[stack.length - 1]] < x) ans[stack.pop()] = x;
        if (j < n) stack.push(j);
    }
    return ans;
};
