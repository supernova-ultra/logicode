class Solution {
    fun singleNumber(nums: IntArray): Int {
        var x = 0
        for (v in nums) x = x xor v
        return x
    }
}
