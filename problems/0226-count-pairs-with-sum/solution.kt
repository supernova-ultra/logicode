class Solution {
    fun countPairs(nums: IntArray, target: Int): Int {
        val seen = HashMap<Int, Int>()
        var pairs = 0
        for (x in nums) {
            pairs += seen[target - x] ?: 0
            seen[x] = (seen[x] ?: 0) + 1
        }
        return pairs
    }
}
