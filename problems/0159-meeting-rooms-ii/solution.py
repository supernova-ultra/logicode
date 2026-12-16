class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        starts = sorted(s for s, _ in intervals)
        ends = sorted(e for _, e in intervals)
        busy = best = j = 0
        for s in starts:
            while ends[j] <= s:
                busy -= 1
                j += 1
            busy += 1
            best = max(best, busy)
        return best
