/**
 * @param {TreeNode} root
 * @param {number} p
 * @param {number} q
 * @return {number}
 */
var lowestCommonAncestor = function(root, p, q) {
    // Iterative: record every node's parent, collect p's ancestors, then climb from q.
    const parent = new Map([[root.val, null]]);
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        for (const child of [node.left, node.right]) {
            if (child) {
                parent.set(child.val, node.val);
                stack.push(child);
            }
        }
    }
    const ancestors = new Set();
    for (let v = p; v !== null; v = parent.get(v)) ancestors.add(v);
    let v = q;
    while (!ancestors.has(v)) v = parent.get(v);
    return v;
};
