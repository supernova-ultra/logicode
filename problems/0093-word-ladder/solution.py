from string import ascii_lowercase


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0
        level, steps = [beginWord], 1
        words.discard(beginWord)
        while level:
            nxt = []
            for w in level:
                for i in range(len(w)):
                    head, tail = w[:i], w[i + 1:]
                    for ch in ascii_lowercase:
                        cand = head + ch + tail
                        if cand in words:
                            if cand == endWord:
                                return steps + 1
                            words.remove(cand)
                            nxt.append(cand)
            level, steps = nxt, steps + 1
        return 0
