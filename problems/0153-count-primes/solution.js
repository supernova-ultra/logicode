/**
 * @param {number} n
 * @return {number}
 */
var countPrimes = function(n) {
    if (n < 3) return 0;
    const composite = new Uint8Array(n);
    let count = 0;
    for (let p = 2; p < n; p++) {
        if (composite[p]) continue;
        count++;
        for (let q = p * p; q < n; q += p) composite[q] = 1;
    }
    return count;
};
