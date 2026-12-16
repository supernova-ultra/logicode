/**
 * @param {TreeNode} root
 * @return {number[][]}
 */
var levelOrder = function(root) {
    const result = [];
    if (!root) return result;
    let current = [root];
    while (current.length > 0) {
        const next = [];
        result.push(current.map((node) => node.val));
        for (const node of current) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        current = next;
    }
    return result;
};
