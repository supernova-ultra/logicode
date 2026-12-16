class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        NEG = float("-inf")
        hold, sold, rest = NEG, NEG, 0
        for p in prices:
            hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
        return max(sold, rest)
