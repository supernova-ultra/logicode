/**
 * @param {TreeNode} root
 * @return {number}
 */
var rob = function(root) {
    const dfs = node => {
        if (!node) return [0, 0];
        const [lt, ls] = dfs(node.left);
        const [rt, rs] = dfs(node.right);
        return [node.val + ls + rs, Math.max(lt, ls) + Math.max(rt, rs)];
    };
    return Math.max(...dfs(root));
};
