/**
 * @param {string} s
 * @return {string}
 */
var longestPalindrome = function(s) {
    const n = s.length;
    let start = 0, length = 1;
    for (let c = 0; c < 2 * n - 1; c++) {
        let l = c >> 1, r = (c + 1) >> 1;
        while (l >= 0 && r < n && s[l] === s[r]) {
            l--;
            r++;
        }
        if (r - l - 1 > length) {
            start = l + 1;
            length = r - l - 1;
        }
    }
    return s.substring(start, start + length);
};
