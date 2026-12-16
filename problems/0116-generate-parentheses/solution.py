class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        out, cur = [], []

        def go(open_, close):
            if len(cur) == 2 * n:
                out.append("".join(cur))
                return
            if open_ < n:
                cur.append("(")
                go(open_ + 1, close)
                cur.pop()
            if close < open_:
                cur.append(")")
                go(open_, close + 1)
                cur.pop()

        go(0, 0)
        return out
