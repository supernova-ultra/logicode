/**
 * @param {number[][]} matrix
 * @param {number} k
 * @return {number}
 */
var kthSmallest = function(matrix, k) {
    const n = matrix.length;
    const count = (x) => {
        let r = n - 1, c = 0, total = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] <= x) { total += r + 1; c++; }
            else r--;
        }
        return total;
    };
    let lo = matrix[0][0], hi = matrix[n - 1][n - 1];
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (count(mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
};
