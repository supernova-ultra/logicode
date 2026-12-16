class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        left = [-1] * n         # nearest strictly smaller on the left
        right = [n] * n         # nearest smaller-or-equal on the right
        stack = []
        for i, x in enumerate(arr):
            while stack and arr[stack[-1]] >= x:
                right[stack.pop()] = i
            left[i] = stack[-1] if stack else -1
            stack.append(i)
        total = 0
        for i, x in enumerate(arr):
            total += x * (i - left[i]) * (right[i] - i)
        return total % MOD
