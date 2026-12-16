class Solution {
    fun hasPathSum(root: TreeNode?, targetSum: Int): Boolean {
        if (root == null) return false
        val rest = targetSum - root.`val`
        if (root.left == null && root.right == null) return rest == 0
        return hasPathSum(root.left, rest) || hasPathSum(root.right, rest)
    }
}
