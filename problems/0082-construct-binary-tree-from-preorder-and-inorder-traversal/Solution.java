class Solution {
    private int[] preorder;
    private final Map<Integer, Integer> index = new HashMap<>();
    private int p = 0;

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        this.preorder = preorder;
        for (int i = 0; i < inorder.length; i++) index.put(inorder[i], i);
        return build(0, inorder.length - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        TreeNode root = new TreeNode(preorder[p++]);
        int k = index.get(root.val);
        root.left = build(lo, k - 1);
        root.right = build(k + 1, hi);
        return root;
    }
}
