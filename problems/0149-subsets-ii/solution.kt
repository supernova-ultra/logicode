class Solution {
    fun subsetsWithDup(nums: IntArray): List<List<Int>> {
        // Group by value: for every distinct x appearing c times, take 0..c copies.
        val groups = nums.toList().groupingBy { it }.eachCount().toList()
        var answer = listOf(listOf<Int>())
        for ((x, c) in groups) {
            val next = mutableListOf<List<Int>>()
            for (subset in answer) {
                for (take in 0..c) next.add(subset + List(take) { x })
            }
            answer = next
        }
        return answer
    }
}
