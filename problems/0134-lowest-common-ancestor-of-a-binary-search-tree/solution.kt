class Solution {
    fun lowestCommonAncestor(root: TreeNode?, p: Int, q: Int): Int {
        var node = root!!
        while (true) {
            node = when {
                p < node.`val` && q < node.`val` -> node.left!!
                p > node.`val` && q > node.`val` -> node.right!!
                else -> return node.`val`
            }
        }
    }
}
