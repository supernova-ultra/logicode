class Solution {
    fun carFleet(target: Int, position: IntArray, speed: IntArray): Int {
        val order = position.indices.sortedByDescending { position[it] }
        var fleets = 0
        var leadD = 0L
        var leadS = 1L
        for (i in order) {
            val d = (target - position[i]).toLong()
            val s = speed[i].toLong()
            if (fleets == 0 || d * leadS > leadD * s) {
                fleets++
                leadD = d
                leadS = s
            }
        }
        return fleets
    }
}
