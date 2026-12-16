/**
 * @param {number[][]} points
 * @return {number}
 */
var maxPoints = function(points) {
    const gcd = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };
    const n = points.length;
    let best = 1;
    for (let i = 0; i < n; i++) {
        const count = new Map();
        for (let j = i + 1; j < n; j++) {
            let dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
            const g = gcd(Math.abs(dx), Math.abs(dy));
            dx /= g;
            dy /= g;
            if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
            const key = dx * 100000 + dy;
            const c = (count.get(key) || 0) + 1;
            count.set(key, c);
            if (c + 1 > best) best = c + 1;
        }
    }
    return best;
};
