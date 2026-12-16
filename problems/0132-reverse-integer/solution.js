/**
 * @param {number} x
 * @return {number}
 */
var reverse = function(x) {
    const MAX = 2147483647, MIN = -2147483648;
    let rev = 0;
    while (x !== 0) {
        const d = x % 10;
        x = Math.trunc(x / 10);
        if (rev > Math.trunc(MAX / 10) || (rev === Math.trunc(MAX / 10) && d > 7)) return 0;
        if (rev < Math.trunc(MIN / 10) || (rev === Math.trunc(MIN / 10) && d < -8)) return 0;
        rev = rev * 10 + d;
    }
    return rev;
};
