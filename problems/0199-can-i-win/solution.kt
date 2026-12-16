class Solution {
    fun canIWin(maxChoosableInteger: Int, desiredTotal: Int): Boolean {
        // Bottom-up over masks: a mask's state depends only on masks with more bits set.
        val m = maxChoosableInteger
        if (desiredTotal <= 0) return true
        if (m * (m + 1) / 2 < desiredTotal) return false
        val full = 1 shl m
        val sum = IntArray(full)
        for (mask in 1 until full) {
            val low = Integer.numberOfTrailingZeros(mask)
            sum[mask] = sum[mask and (mask - 1)] + low + 1
        }
        val win = BooleanArray(full)
        for (mask in full - 1 downTo 0) {
            val rem = desiredTotal - sum[mask]
            if (rem <= 0) continue          // the game is already over here; never asked
            var w = false
            for (i in 0 until m) {
                if (mask shr i and 1 == 0 && (i + 1 >= rem || !win[mask or (1 shl i)])) { w = true; break }
            }
            win[mask] = w
        }
        return win[0]
    }
}
