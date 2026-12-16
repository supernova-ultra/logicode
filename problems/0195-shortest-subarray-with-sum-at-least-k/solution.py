class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        for i, x in enumerate(nums):
            P[i + 1] = P[i] + x
        best = n + 1
        dq = deque()
        for j in range(n + 1):
            while dq and P[j] - P[dq[0]] >= k:
                best = min(best, j - dq.popleft())
            while dq and P[dq[-1]] >= P[j]:
                dq.pop()
            dq.append(j)
        return best if best <= n else -1
