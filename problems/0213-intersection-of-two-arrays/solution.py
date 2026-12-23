class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        seen = set(nums1)
        result = []
        for x in nums2:
            if x in seen:
                result.append(x)
                seen.remove(x)      # so that x is not added again
        return result
