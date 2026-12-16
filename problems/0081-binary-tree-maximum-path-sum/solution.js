/**
 * @param {TreeNode} root
 * @return {number}
 */
var maxPathSum = function(root) {
    let best = root.val;
    const down = (node) => {
        if (!node) return 0;
        const left = Math.max(0, down(node.left));
        const right = Math.max(0, down(node.right));
        best = Math.max(best, node.val + left + right);
        return node.val + Math.max(left, right);
    };
    down(root);
    return best;
};
