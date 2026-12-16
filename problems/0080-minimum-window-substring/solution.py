class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = [0] * 128
        for ch in t:
            need[ord(ch)] += 1
        missing = len(t)
        best_len, best_l = len(s) + 1, 0
        l = 0
        for r, ch in enumerate(s):
            c = ord(ch)
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            while missing == 0:
                if r - l + 1 < best_len:
                    best_len, best_l = r - l + 1, l
                d = ord(s[l])
                need[d] += 1
                if need[d] > 0:
                    missing += 1
                l += 1
        return "" if best_len > len(s) else s[best_l:best_l + best_len]
