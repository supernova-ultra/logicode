class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        left = Counter(magazine)
        for c in ransomNote:
            if left[c] == 0:
                return False
            left[c] -= 1
        return True
