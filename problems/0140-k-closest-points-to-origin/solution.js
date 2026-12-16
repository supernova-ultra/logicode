/**
 * @param {number[][]} points
 * @param {number} k
 * @return {number[][]}
 */
var kClosest = function(points, k) {
    const d = p => p[0] * p[0] + p[1] * p[1];
    return points.slice().sort((a, b) => d(a) - d(b)).slice(0, k);
};
