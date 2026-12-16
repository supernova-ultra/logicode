class Solution {
    fun sortedSquares(nums: IntArray): IntArray {
        val n = nums.size
        val res = IntArray(n)
        var l = 0
        var r = n - 1
        for (pos in n - 1 downTo 0) {
            if (abs(nums[l]) > abs(nums[r])) {
                res[pos] = nums[l] * nums[l]
                l++
            } else {
                res[pos] = nums[r] * nums[r]
                r--
            }
        }
        return res
    }
}
