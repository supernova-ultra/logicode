class Solution {
    fun sumSubarrayMins(arr: IntArray): Int {
        // ends[i] = sum of minimums of subarrays ending at i:
        // ends[i] = ends[p] + arr[i] * (i - p), p = previous strictly smaller element.
        val mod = 1_000_000_007L
        val n = arr.size
        val ends = LongArray(n)
        val stack = IntArray(n)
        var top = 0
        var total = 0L
        for (i in 0 until n) {
            while (top > 0 && arr[stack[top - 1]] >= arr[i]) top--
            val p = if (top > 0) stack[top - 1] else -1
            ends[i] = ((if (p >= 0) ends[p] else 0L) + arr[i].toLong() * (i - p)) % mod
            stack[top++] = i
            total = (total + ends[i]) % mod
        }
        return total.toInt()
    }
}
