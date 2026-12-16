/**
 * @param {TreeNode} root
 * @return {number[][]}
 */
var zigzagLevelOrder = function(root) {
    const result = [];
    let level = root ? [root] : [];
    while (level.length) {
        const vals = level.map(node => node.val);
        if (result.length % 2 === 1) vals.reverse();
        result.push(vals);
        const next = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    return result;
};
