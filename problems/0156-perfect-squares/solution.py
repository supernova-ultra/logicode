class Solution:
    def numSquares(self, n: int) -> int:
        # Lagrange: the answer is at most 4; check 1, then 4 (the 4^a(8b+7) form), then 2, else 3.
        def is_square(x):
            r = int(x ** 0.5)
            while r * r > x:
                r -= 1
            while (r + 1) * (r + 1) <= x:
                r += 1
            return r * r == x

        if is_square(n):
            return 1
        m = n
        while m % 4 == 0:
            m //= 4
        if m % 8 == 7:
            return 4
        k = 1
        while k * k <= n:
            if is_square(n - k * k):
                return 2
            k += 1
        return 3
