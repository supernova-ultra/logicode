class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals = sorted(intervals)
        ans = [-1] * len(queries)
        heap = []
        i = 0
        for x, j in sorted((x, j) for j, x in enumerate(queries)):
            while i < len(intervals) and intervals[i][0] <= x:
                l, r = intervals[i]
                heappush(heap, (r - l + 1, r))
                i += 1
            while heap and heap[0][1] < x:
                heappop(heap)
            if heap:
                ans[j] = heap[0][0]
        return ans
