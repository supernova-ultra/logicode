class Solution {
    fun isBalanced(root: TreeNode?): Boolean = check(root) >= 0

    private fun check(node: TreeNode?): Int {
        if (node == null) return 0
        val l = check(node.left)
        if (l < 0) return -1
        val r = check(node.right)
        if (r < 0 || kotlin.math.abs(l - r) > 1) return -1
        return 1 + maxOf(l, r)
    }
}
