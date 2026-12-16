/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var subarraySum = function(nums, k) {
    const count = new Map([[0, 1]]);
    let sum = 0, answer = 0;
    for (const v of nums) {
        sum += v;
        answer += count.get(sum - k) || 0;
        count.set(sum, (count.get(sum) || 0) + 1);
    }
    return answer;
};
