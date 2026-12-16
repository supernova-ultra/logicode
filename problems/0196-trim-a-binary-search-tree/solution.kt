class Solution {
    fun trimBST(root: TreeNode?, low: Int, high: Int): TreeNode? {
        // Iterative, O(1) extra space.
        var r = root
        while (r != null && (r.`val` < low || r.`val` > high)) r = if (r.`val` < low) r.right else r.left
        if (r == null) return null
        var node: TreeNode = r
        while (true) {
            while (node.left != null && node.left!!.`val` < low) node.left = node.left!!.right
            node = node.left ?: break
        }
        node = r
        while (true) {
            while (node.right != null && node.right!!.`val` > high) node.right = node.right!!.left
            node = node.right ?: break
        }
        return r
    }
}
