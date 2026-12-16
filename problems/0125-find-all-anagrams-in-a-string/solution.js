/**
 * @param {string} s
 * @param {string} p
 * @return {number[]}
 */
var findAnagrams = function(s, p) {
    const m = p.length, need = new Array(26).fill(0), have = new Array(26).fill(0);
    for (const c of p) need[c.charCodeAt(0) - 97]++;
    let matched = need.filter(x => x === 0).length;
    const change = (k, d) => {
        if (have[k] === need[k]) matched--;
        have[k] += d;
        if (have[k] === need[k]) matched++;
    };
    const out = [];
    for (let r = 0; r < s.length; r++) {
        change(s.charCodeAt(r) - 97, 1);
        if (r >= m) change(s.charCodeAt(r - m) - 97, -1);
        if (matched === 26) out.push(r - m + 1);
    }
    return out;
};
