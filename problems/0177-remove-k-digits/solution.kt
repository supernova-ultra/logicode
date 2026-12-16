class Solution {
    fun removeKdigits(num: String, k: Int): String {
        val sb = StringBuilder()
        var left = k
        for (d in num) {
            while (left > 0 && sb.isNotEmpty() && sb[sb.length - 1] > d) {
                sb.setLength(sb.length - 1)
                left--
            }
            // A zero at the very start would be a leading zero anyway: skip it.
            if (sb.isEmpty() && d == '0') continue
            sb.append(d)
        }
        sb.setLength(maxOf(0, sb.length - left))
        return if (sb.isEmpty()) "0" else sb.toString()
    }
}
