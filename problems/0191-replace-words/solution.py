class Solution:
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        END = "$"
        trie = {}
        for root in dictionary:
            node = trie
            for ch in root:
                node = node.setdefault(ch, {})
            node[END] = True
        out = []
        for word in sentence.split(" "):
            node = trie
            res = word
            for i, ch in enumerate(word):
                if ch not in node:
                    break
                node = node[ch]
                if END in node:
                    res = word[:i + 1]
                    break
            out.append(res)
        return " ".join(out)
