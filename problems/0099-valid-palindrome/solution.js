/**
 * @param {string} s
 * @return {boolean}
 */
var isPalindrome = function(s) {
    const ok = c => /[A-Za-z0-9]/.test(c);
    let l = 0, r = s.length - 1;
    while (l < r) {
        if (!ok(s[l])) l++;
        else if (!ok(s[r])) r--;
        else {
            if (s[l].toLowerCase() !== s[r].toLowerCase()) return false;
            l++;
            r--;
        }
    }
    return true;
};
