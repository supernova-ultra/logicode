class Solution:
    def countGoodNumbers(self, n: int) -> int:
        MOD = 10**9 + 7

        def power(a, e):
            result = 1
            a %= MOD
            while e:
                if e & 1:
                    result = result * a % MOD
                a = a * a % MOD
                e >>= 1
            return result

        return power(5, (n + 1) // 2) * power(4, n // 2) % MOD
