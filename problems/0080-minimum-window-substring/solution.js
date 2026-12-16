/**
 * @param {string} s
 * @param {string} t
 * @return {string}
 */
var minWindow = function(s, t) {
    const need = new Int32Array(128);
    for (let i = 0; i < t.length; i++) need[t.charCodeAt(i)]++;
    let missing = t.length, bestLen = Infinity, bestL = 0, l = 0;
    for (let r = 0; r < s.length; r++) {
        const c = s.charCodeAt(r);
        if (need[c] > 0) missing--;
        need[c]--;
        while (missing === 0) {
            if (r - l + 1 < bestLen) {
                bestLen = r - l + 1;
                bestL = l;
            }
            const d = s.charCodeAt(l++);
            if (++need[d] > 0) missing++;
        }
    }
    return bestLen === Infinity ? "" : s.slice(bestL, bestL + bestLen);
};
