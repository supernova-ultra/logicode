class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        m = maxChoosableInteger
        if desiredTotal <= 0:
            return True
        if m * (m + 1) // 2 < desiredTotal:
            return False
        memo = bytearray(1 << m)        # 0 = unknown, 1 = win, 2 = lose; a dict of 10^6 ints is heavy

        def win(mask, rem):
            if memo[mask]:
                return memo[mask] == 1
            res = False
            for i in range(m):
                if not (mask >> i) & 1:
                    if i + 1 >= rem or not win(mask | (1 << i), rem - i - 1):
                        res = True
                        break
            memo[mask] = 1 if res else 2
            return res

        return win(0, desiredTotal)
