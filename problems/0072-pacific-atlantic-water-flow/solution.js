/**
 * @param {number[][]} heights
 * @return {number[][]}
 */
var pacificAtlantic = function(heights) {
    const m = heights.length, n = heights[0].length;
    const climb = (starts) => {
        const seen = Array.from({length: m}, () => new Array(n).fill(false));
        const q = [];
        for (const [r, c] of starts) {
            if (!seen[r][c]) {
                seen[r][c] = true;
                q.push([r, c]);
            }
        }
        const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
        for (let head = 0; head < q.length; head++) {
            const [r, c] = q[head];
            for (const [dr, dc] of dirs) {
                const nr = r + dr, nc = c + dc;
                if (nr >= 0 && nc >= 0 && nr < m && nc < n && !seen[nr][nc] && heights[nr][nc] >= heights[r][c]) {
                    seen[nr][nc] = true;
                    q.push([nr, nc]);
                }
            }
        }
        return seen;
    };
    const ps = [], as = [];
    for (let c = 0; c < n; c++) {
        ps.push([0, c]);
        as.push([m - 1, c]);
    }
    for (let r = 0; r < m; r++) {
        ps.push([r, 0]);
        as.push([r, n - 1]);
    }
    const pac = climb(ps), atl = climb(as);
    const out = [];
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if (pac[r][c] && atl[r][c]) out.push([r, c]);
        }
    }
    return out;
};
