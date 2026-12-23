class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def parts(limit):
            count, cur = 1, 0
            for x in nums:
                cur += x
                if cur > limit:
                    count += 1
                    cur = x
            return count

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if parts(mid) <= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
