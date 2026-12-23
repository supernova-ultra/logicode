class Solution {
    fun secondLargest(nums: IntArray): Int {
        var first = -1
        var second = -1
        for (x in nums) {
            if (x > first) {
                second = first
                first = x
            } else if (x > second && x < first) {
                second = x
            }
        }
        return second
    }
}
