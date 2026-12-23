/**
 * @param {number[][]} grid
 * @return {number}
 */
var islandPerimeter = function(grid) {
    let result = 0;
    for (let r = 0; r < grid.length; r++) {
        for (let c = 0; c < grid[0].length; c++) {
            if (grid[r][c] === 0) continue;
            result += 4;
            if (r > 0 && grid[r - 1][c] === 1) result -= 2;
            if (c > 0 && grid[r][c - 1] === 1) result -= 2;
        }
    }
    return result;
};
