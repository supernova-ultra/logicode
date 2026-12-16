/**
 * @param {number[]} nums
 * @return {number[]}
 */
var majorityElement = function(nums) {
    let c1 = 0, c2 = 1, k1 = 0, k2 = 0;
    for (const x of nums) {
        if (x === c1) k1++;
        else if (x === c2) k2++;
        else if (k1 === 0) { c1 = x; k1 = 1; }
        else if (k2 === 0) { c2 = x; k2 = 1; }
        else { k1--; k2--; }
    }
    const n = nums.length;
    let n1 = 0, n2 = 0;
    for (const x of nums) {
        if (x === c1) n1++;
        else if (x === c2) n2++;
    }
    const res = [];
    if (n1 > Math.floor(n / 3)) res.push(c1);
    if (n2 > Math.floor(n / 3)) res.push(c2);
    return res;
};
