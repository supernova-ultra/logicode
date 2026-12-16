class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        m = len(p)
        if m > len(s):
            return []
        need, have = [0] * 26, [0] * 26
        for c in p:
            need[ord(c) - 97] += 1
        matched = sum(1 for k in range(26) if need[k] == 0)   # an empty window matches zero counts

        def change(k, d):
            nonlocal matched
            if have[k] == need[k]:
                matched -= 1
            have[k] += d
            if have[k] == need[k]:
                matched += 1

        out = []
        for r, c in enumerate(s):
            change(ord(c) - 97, 1)
            if r >= m:
                change(ord(s[r - m]) - 97, -1)
            if matched == 26:
                out.append(r - m + 1)
        return out
