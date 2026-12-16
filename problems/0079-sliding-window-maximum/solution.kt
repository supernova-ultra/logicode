class Solution {
    fun maxSlidingWindow(nums: IntArray, k: Int): IntArray {
        val n = nums.size
        val out = IntArray(n - k + 1)
        val dq = IntArray(n)
        var head = 0
        var tail = 0
        for (i in 0 until n) {
            while (tail > head && nums[dq[tail - 1]] <= nums[i]) tail--
            dq[tail++] = i
            if (dq[head] <= i - k) head++
            if (i >= k - 1) out[i - k + 1] = nums[dq[head]]
        }
        return out
    }
}
