/**
 * @param {number} n
 * @return {string[]}
 */
var generateParenthesis = function(n) {
    const out = [];
    const go = (cur, open, close) => {
        if (cur.length === 2 * n) {
            out.push(cur);
            return;
        }
        if (open < n) go(cur + '(', open + 1, close);
        if (close < open) go(cur + ')', open, close + 1);
    };
    go('', 0, 0);
    return out;
};
