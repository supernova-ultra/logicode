class Solution {
    public int[] rightSideView(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        if (root == null) return new int[0];
        ArrayDeque<TreeNode> q = new ArrayDeque<>();
        q.add(root);
        while (!q.isEmpty()) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                TreeNode node = q.poll();
                if (i == size - 1) out.add(node.val);
                if (node.left != null) q.add(node.left);
                if (node.right != null) q.add(node.right);
            }
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
