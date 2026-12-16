/**
 * @param {number[]} arr
 * @return {number}
 */
var sumSubarrayMins = function(arr) {
    const MOD = 1000000007n;
    const n = arr.length;
    const left = new Int32Array(n), right = new Int32Array(n).fill(n), stack = new Int32Array(n);
    let top = 0;
    for (let i = 0; i < n; i++) {
        while (top > 0 && arr[stack[top - 1]] >= arr[i]) right[stack[--top]] = i;
        left[i] = top > 0 ? stack[top - 1] : -1;
        stack[top++] = i;
    }
    // arr[i] · (i − L) · (R − i) reaches 10^15 — above 2^53, so use BigInt for the product.
    let total = 0n;
    for (let i = 0; i < n; i++) total += BigInt(arr[i] * (i - left[i])) * BigInt(right[i] - i);
    return Number(total % MOD);
};
