class Solution:
    def countDigits(self, n: int) -> int:
        count = 1
        while n >= 10:
            n //= 10
            count += 1
        return count
