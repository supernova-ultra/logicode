class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for v in nums:
            count[v] = count.get(v, 0) + 1
        bucket = [[] for _ in range(len(nums) + 1)]
        for v, f in count.items():
            bucket[f].append(v)
        out = []
        for f in range(len(nums), 0, -1):
            for v in bucket[f]:
                out.append(v)
                if len(out) == k:
                    return out
        return out
