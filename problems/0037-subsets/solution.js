/**
 * @param {number[]} nums
 * @return {number[][]}
 */
var subsets = function(nums) {
    const answer = [], path = [];
    const dfs = (i) => {
        if (i === nums.length) {
            answer.push([...path]);
            return;
        }
        path.push(nums[i]);
        dfs(i + 1);
        path.pop();
        dfs(i + 1);
    };
    dfs(0);
    return answer;
};
