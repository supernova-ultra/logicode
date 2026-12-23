class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(" ")
        if len(words) != len(pattern):
            return False
        word, letter = {}, {}
        for c, w in zip(pattern, words):
            if word.setdefault(c, w) != w or letter.setdefault(w, c) != c:
                return False
        return True
