class Solution {
    private var best = 0

    fun diameterOfBinaryTree(root: TreeNode?): Int {
        height(root)
        return best
    }

    private fun height(node: TreeNode?): Int {
        if (node == null) return 0
        val l = height(node.left)
        val r = height(node.right)
        best = maxOf(best, l + r)
        return 1 + maxOf(l, r)
    }
}
