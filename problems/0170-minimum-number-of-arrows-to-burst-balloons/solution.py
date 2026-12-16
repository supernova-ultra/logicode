class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda p: p[1])
        count, arrow = 1, points[0][1]
        for s, e in points[1:]:
            if s > arrow:
                count += 1
                arrow = e
        return count
