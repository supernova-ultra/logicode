class Solution {
    private int[] dfs(TreeNode node) {
        if (node == null) return new int[] {0, 0};
        int[] l = dfs(node.left), r = dfs(node.right);
        return new int[] {node.val + l[1] + r[1], Math.max(l[0], l[1]) + Math.max(r[0], r[1])};
    }

    public int rob(TreeNode root) {
        int[] res = dfs(root);
        return Math.max(res[0], res[1]);
    }
}
