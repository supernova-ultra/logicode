/**
 * @param {string} digits
 * @return {string[]}
 */
var letterCombinations = function(digits) {
    if (digits.length === 0) return [];
    const keys = ['', '', 'abc', 'def', 'ghi', 'jkl', 'mno', 'pqrs', 'tuv', 'wxyz'];
    let out = [''];
    for (const d of digits) {
        const next = [];
        for (const s of out) for (const c of keys[+d]) next.push(s + c);
        out = next;
    }
    return out;
};
