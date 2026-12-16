class Solution {
    fun rotate(nums: IntArray, k: Int) {
        val n = nums.size
        val s = k % n
        rev(nums, 0, n - 1)
        rev(nums, 0, s - 1)
        rev(nums, s, n - 1)
    }

    private fun rev(a: IntArray, lo: Int, hi: Int) {
        var l = lo
        var r = hi
        while (l < r) {
            val t = a[l]
            a[l++] = a[r]
            a[r--] = t
        }
    }
}
