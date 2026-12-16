class Solution {
    fun asteroidCollision(asteroids: IntArray): IntArray {
        val st = IntArray(asteroids.size)
        var top = 0
        for (a in asteroids) {
            var alive = true
            while (alive && a < 0 && top > 0 && st[top - 1] > 0) {
                if (st[top - 1] < -a) {
                    top--
                    continue
                }
                if (st[top - 1] == -a) top--
                alive = false
            }
            if (alive) st[top++] = a
        }
        return st.copyOf(top)
    }
}
