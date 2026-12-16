/**
 * @param {number} maxChoosableInteger
 * @param {number} desiredTotal
 * @return {boolean}
 */
var canIWin = function(maxChoosableInteger, desiredTotal) {
    const m = maxChoosableInteger;
    if (desiredTotal <= 0) return true;
    if (m * (m + 1) / 2 < desiredTotal) return false;
    const memo = new Int8Array(1 << m);
    const win = (mask, rem) => {
        if (memo[mask]) return memo[mask] === 1;
        let res = false;
        for (let i = 0; i < m && !res; i++)
            if (!(mask >> i & 1) && (i + 1 >= rem || !win(mask | 1 << i, rem - i - 1))) res = true;
        memo[mask] = res ? 1 : 2;
        return res;
    };
    return win(0, desiredTotal);
};
