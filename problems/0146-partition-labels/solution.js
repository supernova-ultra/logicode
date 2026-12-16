/**
 * @param {string} s
 * @return {number[]}
 */
var partitionLabels = function(s) {
    const last = new Map();
    for (let i = 0; i < s.length; i++) last.set(s[i], i);
    const out = [];
    let start = 0, end = 0;
    for (let i = 0; i < s.length; i++) {
        end = Math.max(end, last.get(s[i]));
        if (i === end) {
            out.push(end - start + 1);
            start = i + 1;
        }
    }
    return out;
};
