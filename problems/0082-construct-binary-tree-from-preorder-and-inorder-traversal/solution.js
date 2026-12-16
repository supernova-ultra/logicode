/**
 * @param {number[]} preorder
 * @param {number[]} inorder
 * @return {TreeNode}
 */
var buildTree = function(preorder, inorder) {
    const index = new Map();
    inorder.forEach((v, i) => index.set(v, i));
    let p = 0;
    const build = (lo, hi) => {
        if (lo > hi) return null;
        const root = new TreeNode(preorder[p++]);
        const k = index.get(root.val);
        root.left = build(lo, k - 1);
        root.right = build(k + 1, hi);
        return root;
    };
    return build(0, inorder.length - 1);
};
