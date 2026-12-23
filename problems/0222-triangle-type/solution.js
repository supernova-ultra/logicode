/**
 * @param {number} a
 * @param {number} b
 * @param {number} c
 * @return {string}
 */
var triangleType = function(a, b, c) {
    if (a + b <= c || a + c <= b || b + c <= a) return "none";
    if (a === b && b === c) return "equilateral";
    if (a === b || b === c || a === c) return "isosceles";
    return "scalene";
};
