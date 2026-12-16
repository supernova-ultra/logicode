class Solution:
    def countVowels(self, s: str) -> int:
        count = 0
        for c in s:
            if c.lower() in "aeiou":
                count += 1
        return count
