class Solution {
    // Merge sort over indices: while merging, count how many right-half elements jumped ahead.
    private lateinit var a: IntArray
    private lateinit var idx: IntArray
    private lateinit var tmp: IntArray
    private lateinit var res: IntArray

    fun countSmaller(nums: IntArray): IntArray {
        val n = nums.size
        a = nums
        idx = IntArray(n) { it }
        tmp = IntArray(n)
        res = IntArray(n)
        sort(0, n)
        return res
    }

    private fun sort(lo: Int, hi: Int) {
        if (hi - lo < 2) return
        val mid = (lo + hi) / 2
        sort(lo, mid)
        sort(mid, hi)
        var i = lo
        var j = mid
        var k = lo
        while (i < mid || j < hi) {
            if (j == hi || (i < mid && a[idx[i]] <= a[idx[j]])) {
                res[idx[i]] += j - mid
                tmp[k++] = idx[i++]
            } else {
                tmp[k++] = idx[j++]
            }
        }
        for (p in lo until hi) idx[p] = tmp[p]
    }
}
