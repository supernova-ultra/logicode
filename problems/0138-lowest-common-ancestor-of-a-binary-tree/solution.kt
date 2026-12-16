class Solution {
    private fun find(node: TreeNode?, p: Int, q: Int): TreeNode? {
        if (node == null || node.`val` == p || node.`val` == q) return node
        val l = find(node.left, p, q)
        val r = find(node.right, p, q)
        if (l != null && r != null) return node
        return l ?: r
    }

    fun lowestCommonAncestor(root: TreeNode?, p: Int, q: Int): Int = find(root, p, q)!!.`val`
}
