/**
 * @param {number} x
 * @return {boolean}
 */
var isPalindrome = function(x) {
    if (x < 0) return false;
    let rev = 0, t = x;
    while (t > 0) {
        rev = rev * 10 + (t % 10);
        t = Math.floor(t / 10);
    }
    return rev === x;
};
