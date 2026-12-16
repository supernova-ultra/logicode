/**
 * @param {string} s
 * @return {boolean}
 */
var isValid = function(s) {
    const pair = { ')': '(', ']': '[', '}': '{' };
    const stack = [];
    for (const c of s) {
        if (c in pair) {
            if (stack.length === 0 || stack.pop() !== pair[c]) return false;
        } else {
            stack.push(c);
        }
    }
    return stack.length === 0;
};
