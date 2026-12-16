class Solution {
    fun lengthOfLIS(nums: IntArray, k: Int): Int {
        // Recursive (top-down) segment tree over the values 0..maxV.
        val maxV = nums.max()
        val tree = IntArray(4 * (maxV + 1))
        fun query(node: Int, nl: Int, nr: Int, l: Int, r: Int): Int {
            if (r < nl || nr < l) return 0
            if (l <= nl && nr <= r) return tree[node]
            val mid = (nl + nr) / 2
            return maxOf(query(2 * node, nl, mid, l, r), query(2 * node + 1, mid + 1, nr, l, r))
        }
        fun update(node: Int, nl: Int, nr: Int, pos: Int, v: Int) {
            if (nl == nr) { tree[node] = maxOf(tree[node], v); return }
            val mid = (nl + nr) / 2
            if (pos <= mid) update(2 * node, nl, mid, pos, v) else update(2 * node + 1, mid + 1, nr, pos, v)
            tree[node] = maxOf(tree[2 * node], tree[2 * node + 1])
        }
        var best = 0
        for (x in nums) {
            val cur = query(1, 0, maxV, maxOf(0, x - k), x - 1) + 1
            best = maxOf(best, cur)
            update(1, 0, maxV, x, cur)
        }
        return best
    }
}
