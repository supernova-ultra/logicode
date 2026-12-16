/**
 * @param {string} s
 * @param {number} k
 * @return {number}
 */
var characterReplacement = function(s, k) {
    const count = new Array(26).fill(0);
    let l = 0, top = 0, best = 0;
    for (let r = 0; r < s.length; r++) {
        const c = s.charCodeAt(r) - 65;
        top = Math.max(top, ++count[c]);
        if (r - l + 1 - top > k) count[s.charCodeAt(l++) - 65]--;
        best = Math.max(best, r - l + 1);
    }
    return best;
};
