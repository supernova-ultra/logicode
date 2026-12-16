class Solution {
    private fun mirror(a: TreeNode?, b: TreeNode?): Boolean {
        if (a == null || b == null) return a === b
        return a.`val` == b.`val` && mirror(a.left, b.right) && mirror(a.right, b.left)
    }

    fun isSymmetric(root: TreeNode?): Boolean = mirror(root?.left, root?.right)
}
