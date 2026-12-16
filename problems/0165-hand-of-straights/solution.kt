class Solution {
    fun isNStraightHand(hand: IntArray, groupSize: Int): Boolean {
        if (hand.size % groupSize != 0) return false
        val sorted = hand.sortedArray()
        val count = HashMap<Int, Int>()
        for (x in sorted) count[x] = (count[x] ?: 0) + 1
        for (x in sorted) {
            val c = count[x] ?: 0
            if (c == 0) continue
            for (i in 0 until groupSize) {
                val y = x.toLong() + i
                val have = if (y > Int.MAX_VALUE) 0 else count[y.toInt()] ?: 0
                if (have < c) return false
                count[y.toInt()] = have - c
            }
        }
        return true
    }
}
