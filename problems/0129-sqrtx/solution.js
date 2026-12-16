/**
 * @param {number} x
 * @return {number}
 */
var mySqrt = function(x) {
    let lo = 0, hi = x;
    while (lo < hi) {
        const mid = Math.floor((lo + hi + 1) / 2);   // compare as mid <= x / mid: no huge products
        if (mid <= x / mid) lo = mid;
        else hi = mid - 1;
    }
    return lo;
};
