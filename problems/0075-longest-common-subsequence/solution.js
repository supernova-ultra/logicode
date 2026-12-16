/**
 * @param {string} text1
 * @param {string} text2
 * @return {number}
 */
var longestCommonSubsequence = function(text1, text2) {
    const m = text2.length;
    let prev = new Int32Array(m + 1), cur = new Int32Array(m + 1);
    for (const a of text1) {
        for (let j = 1; j <= m; j++) {
            cur[j] = a === text2[j - 1] ? prev[j - 1] + 1 : Math.max(prev[j], cur[j - 1]);
        }
        [prev, cur] = [cur, prev];
    }
    return prev[m];
};
