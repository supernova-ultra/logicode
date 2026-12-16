class Solution {
    private var best = 0

    fun maxPathSum(root: TreeNode?): Int {
        best = root!!.`val`
        down(root)
        return best
    }

    private fun down(node: TreeNode?): Int {
        if (node == null) return 0
        val left = maxOf(0, down(node.left))
        val right = maxOf(0, down(node.right))
        best = maxOf(best, node.`val` + left + right)
        return node.`val` + maxOf(left, right)
    }
}
