class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ways = [0] * (amount + 1)
        ways[0] = 1
        for c in coins:
            for s in range(c, amount + 1):
                ways[s] += ways[s - c]
        return ways[amount]
