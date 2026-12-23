class Solution:
    def calculate(self, s: str) -> int:
        result, sign, number = 0, 1, 0
        stack = []
        for c in s:
            if c.isdigit():
                number = number * 10 + int(c)
            elif c in "+-":
                result += sign * number
                number = 0
                sign = 1 if c == "+" else -1
            elif c == "(":
                stack.append((result, sign))
                result, sign = 0, 1
            elif c == ")":
                result += sign * number
                number = 0
                before, outer = stack.pop()
                result = before + outer * result
                sign = 1
        return result + sign * number
