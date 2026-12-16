/**
 * @param {string} s
 * @return {number}
 */
var longestPalindrome = function(s) {
    const count = new Map();
    for (const ch of s) count.set(ch, (count.get(ch) || 0) + 1);
    let length = 0, odd = false;
    for (const k of count.values()) {
        length += Math.floor(k / 2) * 2;
        if (k % 2 === 1) odd = true;
    }
    return length + (odd ? 1 : 0);
};
