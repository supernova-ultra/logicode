class Solution {
    fun subarraySum(nums: IntArray, k: Int): Long {
        val count = HashMap<Int, Int>()
        count[0] = 1
        var sum = 0
        var answer = 0L
        for (v in nums) {
            sum += v
            answer += count.getOrDefault(sum - k, 0)
            count[sum] = count.getOrDefault(sum, 0) + 1
        }
        return answer
    }
}
