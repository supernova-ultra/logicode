/**
 * @param {string} s
 * @return {number}
 */
var numDecodings = function(s) {
    let prev2 = 1, prev1 = s[0] !== '0' ? 1 : 0;
    for (let i = 2; i <= s.length; i++) {
        let cur = s[i - 1] !== '0' ? prev1 : 0;
        const two = Number(s.slice(i - 2, i));
        if (two >= 10 && two <= 26) cur += prev2;
        prev2 = prev1;
        prev1 = cur;
    }
    return prev1;
};
