/**
 * @param {string} num1
 * @param {string} num2
 * @return {string}
 */
var multiply = function(num1, num2) {
    const m = num1.length, n = num2.length;
    const res = new Array(m + n).fill(0);
    for (let i = m - 1; i >= 0; i--) {
        const a = num1.charCodeAt(i) - 48;
        for (let j = n - 1; j >= 0; j--) {
            const p = a * (num2.charCodeAt(j) - 48) + res[i + j + 1];
            res[i + j + 1] = p % 10;
            res[i + j] += Math.floor(p / 10);
        }
    }
    const s = res.join('').replace(/^0+/, '');
    return s || '0';
};
