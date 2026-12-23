/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number}
 */
var countOccurrences = function(nums, target) {
    let count = 0;
    for (const x of nums) {
        if (x === target) count++;
    }
    return count;
};
