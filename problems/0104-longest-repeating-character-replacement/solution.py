class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        l = top = best = 0
        for r, ch in enumerate(s):
            c = ord(ch) - 65
            count[c] += 1
            top = max(top, count[c])
            if r - l + 1 - top > k:
                count[ord(s[l]) - 65] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best
