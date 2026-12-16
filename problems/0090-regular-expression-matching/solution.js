/**
 * @param {string} s
 * @param {string} p
 * @return {boolean}
 */
var isMatch = function(s, p) {
    const n = s.length, m = p.length;
    const dp = Array.from({length: n + 1}, () => new Uint8Array(m + 1));
    dp[n][m] = 1;
    for (let i = n; i >= 0; i--) {
        for (let j = m - 1; j >= 0; j--) {
            const first = i < n && (p[j] === s[i] || p[j] === '.');
            if (j + 1 < m && p[j + 1] === '*') dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j]) ? 1 : 0;
            else dp[i][j] = first && dp[i + 1][j + 1] ? 1 : 0;
        }
    }
    return dp[0][0] === 1;
};
