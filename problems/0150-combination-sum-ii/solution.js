/**
 * @param {number[]} candidates
 * @param {number} target
 * @return {number[][]}
 */
var combinationSum2 = function(candidates, target) {
    const c = [...candidates].sort((a, b) => a - b);
    const answer = [], path = [];
    const dfs = (start, left) => {
        if (left === 0) {
            answer.push([...path]);
            return;
        }
        for (let i = start; i < c.length && c[i] <= left; i++) {
            if (i > start && c[i] === c[i - 1]) continue;
            path.push(c[i]);
            dfs(i + 1, left - c[i]);
            path.pop();
        }
    };
    dfs(0, target);
    return answer;
};
