/**
 * @param {number[][]} points
 * @return {number}
 */
var findMinArrowShots = function(points) {
    points.sort((a, b) => a[1] - b[1]);
    let count = 1, arrow = points[0][1];
    for (const [s, e] of points) {
        if (s > arrow) {
            count++;
            arrow = e;
        }
    }
    return count;
};
