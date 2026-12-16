class Solution {
    private lateinit var preorder: IntArray
    private val index = HashMap<Int, Int>()
    private var p = 0

    fun buildTree(preorder: IntArray, inorder: IntArray): TreeNode? {
        this.preorder = preorder
        for (i in inorder.indices) index[inorder[i]] = i
        return build(0, inorder.size - 1)
    }

    private fun build(lo: Int, hi: Int): TreeNode? {
        if (lo > hi) return null
        val root = TreeNode(preorder[p++])
        val k = index.getValue(root.`val`)
        root.left = build(lo, k - 1)
        root.right = build(k + 1, hi)
        return root
    }
}
