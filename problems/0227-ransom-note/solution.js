/**
 * @param {string} ransomNote
 * @param {string} magazine
 * @return {boolean}
 */
var canConstruct = function(ransomNote, magazine) {
    const left = new Map();
    for (const c of magazine) left.set(c, (left.get(c) ?? 0) + 1);
    for (const c of ransomNote) {
        const k = left.get(c) ?? 0;
        if (k === 0) return false;
        left.set(c, k - 1);
    }
    return true;
};
