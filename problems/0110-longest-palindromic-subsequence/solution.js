/**
 * @param {string} s
 * @return {number}
 */
var longestPalindromeSubseq = function(s) {
    const n = s.length;
    let nxt = new Int32Array(n);
    for (let i = n - 1; i >= 0; i--) {
        const cur = new Int32Array(n);
        cur[i] = 1;
        for (let j = i + 1; j < n; j++) {
            cur[j] = s[i] === s[j] ? 2 + nxt[j - 1] : Math.max(nxt[j], cur[j - 1]);
        }
        nxt = cur;
    }
    return nxt[n - 1];
};
