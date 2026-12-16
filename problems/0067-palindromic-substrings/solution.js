/**
 * @param {string} s
 * @return {number}
 */
var countSubstrings = function(s) {
    const n = s.length;
    let count = 0;
    for (let centre = 0; centre < 2 * n - 1; centre++) {
        let l = centre >> 1, r = l + (centre & 1);
        while (l >= 0 && r < n && s[l] === s[r]) {
            count++;
            l--;
            r++;
        }
    }
    return count;
};
