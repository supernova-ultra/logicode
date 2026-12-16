class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for t in tokens:
            if t in ("+", "-", "*", "/"):
                b, a = st.pop(), st.pop()
                if t == "+":
                    st.append(a + b)
                elif t == "-":
                    st.append(a - b)
                elif t == "*":
                    st.append(a * b)
                else:
                    q = abs(a) // abs(b)               # exact integer division, toward zero
                    st.append(q if (a < 0) == (b < 0) else -q)
            else:
                st.append(int(t))
        return st[0]
