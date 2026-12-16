class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        nums = list(range(1, n + 1))
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i
        k -= 1
        out = []
        for i in range(n, 0, -1):
            idx, k = divmod(k, fact[i - 1])
            out.append(str(nums.pop(idx)))
        return " ".join(out)
