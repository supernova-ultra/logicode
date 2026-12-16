class Solution {
    fun majorityElement(nums: IntArray): IntArray {
        // A plain counting version: a hash map of counts.
        val count = HashMap<Int, Int>()
        for (x in nums) count[x] = (count[x] ?: 0) + 1
        return count.filter { it.value > nums.size / 3 }.keys.toIntArray()
    }
}
