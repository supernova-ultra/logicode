class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m, n = len(num1), len(num2)
        a = [ord(c) - 48 for c in num1]
        b = [ord(c) - 48 for c in num2]
        res = [0] * (m + n)
        # Add every column's products first, then push the carries once: fewer operations in Python.
        for i in range(m - 1, -1, -1):
            ai = a[i]
            if ai == 0:
                continue
            base = i + 1
            for j in range(n - 1, -1, -1):
                res[base + j] += ai * b[j]
        carry = 0
        for k in range(m + n - 1, -1, -1):
            carry += res[k]
            res[k] = carry % 10
            carry //= 10
        s = "".join(map(str, res)).lstrip("0")
        return s or "0"
