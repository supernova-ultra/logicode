/**
 * @param {string} s
 * @return {number}
 */
var myAtoi = function(s) {
    let i = 0;
    const n = s.length;
    while (i < n && s[i] === ' ') i++;
    let sign = 1;
    if (i < n && (s[i] === '+' || s[i] === '-')) {
        if (s[i] === '-') sign = -1;
        i++;
    }
    const limit = sign < 0 ? 2147483648 : 2147483647;
    let num = 0;
    while (i < n && s[i] >= '0' && s[i] <= '9') {
        const d = s.charCodeAt(i) - 48;
        if (num > Math.floor((limit - d) / 10)) return sign * limit;
        num = num * 10 + d;
        i++;
    }
    return sign * num || 0;
};
