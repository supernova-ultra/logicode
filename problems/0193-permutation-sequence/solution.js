/**
 * @param {number} n
 * @param {number} k
 * @return {string}
 */
var getPermutation = function(n, k) {
    const nums = [];
    for (let i = 1; i <= n; i++) nums.push(i);
    const fact = [1];
    for (let i = 1; i <= n; i++) fact.push(fact[i - 1] * i);
    k -= 1;
    const out = [];
    for (let i = n; i >= 1; i--) {
        const idx = Math.floor(k / fact[i - 1]);
        k -= idx * fact[i - 1];
        out.push(nums.splice(idx, 1)[0]);
    }
    return out.join(" ");
};
