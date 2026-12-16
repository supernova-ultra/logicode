class Solution {
    fun predictTheWinner(nums: IntArray): Boolean {
        // Full 2D table of the best score difference, filled by range length.
        val n = nums.size
        val diff = Array(n) { LongArray(n) }
        for (i in 0 until n) diff[i][i] = nums[i].toLong()
        for (len in 2..n) {
            for (l in 0..n - len) {
                val r = l + len - 1
                diff[l][r] = maxOf(nums[l] - diff[l + 1][r], nums[r] - diff[l][r - 1])
            }
        }
        return diff[0][n - 1] >= 0
    }
}
