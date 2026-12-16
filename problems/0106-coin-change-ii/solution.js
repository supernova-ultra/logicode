/**
 * @param {number} amount
 * @param {number[]} coins
 * @return {number}
 */
var change = function(amount, coins) {
    const ways = new Array(amount + 1).fill(0);
    ways[0] = 1;
    for (const c of coins) {
        for (let s = c; s <= amount; s++) ways[s] += ways[s - c];
    }
    return ways[amount];
};
