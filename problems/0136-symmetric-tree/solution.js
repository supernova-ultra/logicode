/**
 * @param {TreeNode} root
 * @return {boolean}
 */
var isSymmetric = function(root) {
    // Iterative: a queue of pairs that must mirror each other.
    const queue = [[root.left, root.right]];
    for (let i = 0; i < queue.length; i++) {
        const [a, b] = queue[i];
        if (!a && !b) continue;
        if (!a || !b || a.val !== b.val) return false;
        queue.push([a.left, b.right], [a.right, b.left]);
    }
    return true;
};
