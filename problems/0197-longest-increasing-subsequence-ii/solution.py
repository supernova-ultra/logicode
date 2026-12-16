class Solution:
    def lengthOfLIS(self, nums: List[int], k: int) -> int:
        size = 1
        while size <= max(nums):
            size *= 2
        tree = [0] * (2 * size)
        best = 0
        for x in nums:
            # Maximum over the values [max(0, x - k), x - 1], bottom-up.
            lo, hi = max(0, x - k) + size, x - 1 + size + 1
            m = 0
            while lo < hi:
                if lo & 1:
                    if tree[lo] > m:
                        m = tree[lo]
                    lo += 1
                if hi & 1:
                    hi -= 1
                    if tree[hi] > m:
                        m = tree[hi]
                lo >>= 1
                hi >>= 1
            cur = m + 1
            if cur > best:
                best = cur
            i = x + size
            while i and tree[i] < cur:
                tree[i] = cur
                i >>= 1
        return best
