class Solution {
    fun intersection(nums1: IntArray, nums2: IntArray): IntArray {
        val seen = HashSet<Int>()
        for (x in nums1) seen.add(x)
        val result = ArrayList<Int>()
        for (x in nums2) {
            if (seen.remove(x)) result.add(x)   // true only the first time
        }
        return result.toIntArray()
    }
}
