class Solution {
    fun rob(root: TreeNode?): Int {
        // Iterative post-order: take/skip stored per node.
        val order = mutableListOf<TreeNode>()
        val stack = ArrayDeque<TreeNode>()
        stack.addLast(root!!)
        while (stack.isNotEmpty()) {
            val n = stack.removeLast()
            order.add(n)
            n.left?.let { stack.addLast(it) }
            n.right?.let { stack.addLast(it) }
        }
        val take = HashMap<TreeNode, Int>()
        val skip = HashMap<TreeNode, Int>()
        for (n in order.asReversed()) {
            val lt = n.left?.let { take[it]!! } ?: 0
            val ls = n.left?.let { skip[it]!! } ?: 0
            val rt = n.right?.let { take[it]!! } ?: 0
            val rs = n.right?.let { skip[it]!! } ?: 0
            take[n] = n.`val` + ls + rs
            skip[n] = maxOf(lt, ls) + maxOf(rt, rs)
        }
        return maxOf(take[root]!!, skip[root]!!)
    }
}
