class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [-1] * n
        stack = []
        for j in range(2 * n):
            x = nums[j % n]
            while stack and nums[stack[-1]] < x:
                ans[stack.pop()] = x
            if j < n:
                stack.append(j)
        return ans
