/**
 * @param {string} s1
 * @param {string} s2
 * @return {boolean}
 */
var checkInclusion = function(s1, s2) {
    const m = s1.length, need = new Array(26).fill(0), have = new Array(26).fill(0);
    for (const c of s1) need[c.charCodeAt(0) - 97]++;
    let matched = need.filter(x => x === 0).length;
    const change = (k, d) => {
        if (have[k] === need[k]) matched--;
        have[k] += d;
        if (have[k] === need[k]) matched++;
    };
    for (let r = 0; r < s2.length; r++) {
        change(s2.charCodeAt(r) - 97, 1);
        if (r >= m) change(s2.charCodeAt(r - m) - 97, -1);
        if (matched === 26) return true;
    }
    return false;
};
