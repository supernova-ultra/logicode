class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        s, e = newInterval
        out, i, n = [], 0, len(intervals)
        while i < n and intervals[i][1] < s:          # entirely to the left
            out.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= e:         # overlapping: merge
            s = min(s, intervals[i][0])
            e = max(e, intervals[i][1])
            i += 1
        out.append([s, e])
        out.extend(intervals[i:])                     # entirely to the right
        return out
