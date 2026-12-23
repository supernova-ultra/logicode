class Solution {
    fun triangleType(a: Int, b: Int, c: Int): String = when {
        a + b <= c || a + c <= b || b + c <= a -> "none"
        a == b && b == c -> "equilateral"
        a == b || b == c || a == c -> "isosceles"
        else -> "scalene"
    }
}
