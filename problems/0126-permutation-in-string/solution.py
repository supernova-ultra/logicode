class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        need, have = [0] * 26, [0] * 26
        for c in s1:
            need[ord(c) - 97] += 1
        matched = sum(1 for k in range(26) if need[k] == 0)

        def change(k, d):
            nonlocal matched
            if have[k] == need[k]:
                matched -= 1
            have[k] += d
            if have[k] == need[k]:
                matched += 1

        for r, c in enumerate(s2):
            change(ord(c) - 97, 1)
            if r >= m:
                change(ord(s2[r - m]) - 97, -1)
            if matched == 26:
                return True
        return False
