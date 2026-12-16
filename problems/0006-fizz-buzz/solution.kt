class Solution {
    fun fizzBuzz(n: Int): Array<String> {
        return Array(n) { k ->
            val i = k + 1
            when {
                i % 15 == 0 -> "FizzBuzz"
                i % 3 == 0 -> "Fizz"
                i % 5 == 0 -> "Buzz"
                else -> i.toString()
            }
        }
    }
}
