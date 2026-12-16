/**
 * @param {string} s
 * @param {string} t
 * @return {number}
 */
var numDistinct = function(s, t) {
    const n = t.length;
    const ways = new Array(n + 1).fill(0);
    ways[0] = 1;
    for (const c of s) {
        for (let j = n; j >= 1; j--) {
            if (t[j - 1] === c) ways[j] += ways[j - 1];
        }
    }
    return ways[n];
};
