class Solution {
    fun kthSmallest(root: TreeNode?, k: Int): Int {
        val stack = ArrayList<TreeNode>()
        var node = root
        var left = k
        while (true) {
            while (node != null) {
                stack.add(node)
                node = node.left
            }
            val top = stack.removeAt(stack.size - 1)
            if (--left == 0) return top.`val`
            node = top.right
        }
    }
}
