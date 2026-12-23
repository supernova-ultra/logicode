class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums = sorted(nums)
        n = len(nums)
        best = nums[0] + nums[1] + nums[2]
        best_dist = abs(best - target)
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            first = nums[i]
            l, r = i + 1, n - 1
            while l < r:
                s = first + nums[l] + nums[r]
                if s == target:
                    return s
                d = s - target if s > target else target - s
                if d < best_dist or (d == best_dist and s < best):
                    best, best_dist = s, d
                if s < target:
                    l += 1
                else:
                    r -= 1
        return best
