/**
 * @param {number[]} nums
 * @return {number[]}
 */
var runningSum = function(nums) {
    const result = [];
    let sum = 0;
    for (const x of nums) {
        sum += x;
        result.push(sum);
    }
    return result;
};
