class Solution {
    private fun dfs(node: TreeNode?, best: Int): Int {
        if (node == null) return 0
        val good = if (node.`val` >= best) 1 else 0
        val next = maxOf(best, node.`val`)
        return good + dfs(node.left, next) + dfs(node.right, next)
    }

    fun goodNodes(root: TreeNode?): Int = dfs(root, Int.MIN_VALUE)
}
