class Solution {
    fun rightSideView(root: TreeNode?): IntArray {
        val out = ArrayList<Int>()
        if (root == null) return IntArray(0)
        var level = listOf(root)
        while (level.isNotEmpty()) {
            out.add(level.last().`val`)
            val next = ArrayList<TreeNode>()
            for (node in level) {
                node.left?.let { next.add(it) }
                node.right?.let { next.add(it) }
            }
            level = next
        }
        return out.toIntArray()
    }
}
