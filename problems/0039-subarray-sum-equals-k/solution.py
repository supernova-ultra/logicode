class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = {0: 1}
        total = answer = 0
        for v in nums:
            total += v
            answer += count.get(total - k, 0)
            count[total] = count.get(total, 0) + 1
        return answer
