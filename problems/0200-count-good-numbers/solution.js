/**
 * @param {number} n
 * @return {number}
 */
var countGoodNumbers = function(n) {
    const MOD = 1000000007n;
    const power = (a, e) => {
        let result = 1n;
        a %= MOD;
        while (e > 0n) {
            if (e & 1n) result = result * a % MOD;
            a = a * a % MOD;
            e >>= 1n;
        }
        return result;
    };
    const N = BigInt(n);
    return Number(power(5n, (N + 1n) / 2n) * power(4n, N / 2n) % MOD);
};
