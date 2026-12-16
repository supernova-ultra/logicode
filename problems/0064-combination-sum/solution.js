/**
 * @param {number[]} candidates
 * @param {number} target
 * @return {number[][]}
 */
var combinationSum = function(candidates, target) {
    const c = [...candidates].sort((a, b) => a - b);
    const out = [], path = [];
    const dfs = (start, remaining) => {
        if (remaining === 0) {
            out.push([...path]);
            return;
        }
        for (let i = start; i < c.length && c[i] <= remaining; i++) {
            path.push(c[i]);
            dfs(i, remaining - c[i]);
            path.pop();
        }
    };
    dfs(0, target);
    return out;
};
