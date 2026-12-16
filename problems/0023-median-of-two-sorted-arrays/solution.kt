class Solution {
    fun findMedianSortedArrays(nums1: IntArray, nums2: IntArray): Double {
        if (nums1.size > nums2.size) return findMedianSortedArrays(nums2, nums1)
        val m = nums1.size
        val n = nums2.size
        val half = (m + n + 1) / 2
        var lo = 0
        var hi = m
        while (lo <= hi) {
            val i = (lo + hi) / 2
            val j = half - i
            val l1 = if (i > 0) nums1[i - 1] else Int.MIN_VALUE
            val r1 = if (i < m) nums1[i] else Int.MAX_VALUE
            val l2 = if (j > 0) nums2[j - 1] else Int.MIN_VALUE
            val r2 = if (j < n) nums2[j] else Int.MAX_VALUE
            if (l1 <= r2 && l2 <= r1) {
                if ((m + n) % 2 == 1) return maxOf(l1, l2).toDouble()
                return (maxOf(l1, l2).toDouble() + minOf(r1, r2)) / 2.0
            }
            if (l1 > r2) hi = i - 1 else lo = i + 1
        }
        return 0.0
    }
}
