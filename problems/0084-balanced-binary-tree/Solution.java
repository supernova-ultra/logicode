class Solution {
    public boolean isBalanced(TreeNode root) {
        return check(root) >= 0;
    }

    private int check(TreeNode node) {
        if (node == null) return 0;
        int l = check(node.left);
        if (l < 0) return -1;
        int r = check(node.right);
        if (r < 0 || Math.abs(l - r) > 1) return -1;
        return 1 + Math.max(l, r);
    }
}
