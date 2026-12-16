class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        OFFSET, M = 10**4 + 1, 2 * 10**4 + 1
        tree = [0] * (M + 1)
        res = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            j = nums[i] + OFFSET - 1          # values strictly smaller than nums[i]
            s = 0
            while j > 0:
                s += tree[j]
                j -= j & -j
            res[i] = s
            j = nums[i] + OFFSET
            while j <= M:
                tree[j] += 1
                j += j & -j
        return res
