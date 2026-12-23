/**
 * @param {number[]} nums
 * @return {number}
 */
var secondLargest = function(nums) {
    let first = -1, second = -1;
    for (const x of nums) {
        if (x > first) {
            second = first;
            first = x;
        } else if (x > second && x < first) {
            second = x;
        }
    }
    return second;
};
