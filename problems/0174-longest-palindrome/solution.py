class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s).values()
        pairs = sum(k // 2 * 2 for k in counts)
        return pairs + (1 if any(k % 2 for k in counts) else 0)
