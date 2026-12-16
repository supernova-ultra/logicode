class Solution {
    fun topKFrequent(nums: IntArray, k: Int): IntArray {
        val count = HashMap<Int, Int>()
        for (v in nums) count[v] = count.getOrDefault(v, 0) + 1
        val bucket = List(nums.size + 1) { mutableListOf<Int>() }
        for ((v, f) in count) bucket[f].add(v)
        val out = mutableListOf<Int>()
        for (f in nums.size downTo 1) {
            for (v in bucket[f]) {
                out.add(v)
                if (out.size == k) return out.toIntArray()
            }
        }
        return out.toIntArray()
    }
}
