class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        best = 1
        for i in range(n):
            x1, y1 = points[i]
            count = {}
            for j in range(i + 1, n):
                dx, dy = points[j][0] - x1, points[j][1] - y1
                g = math.gcd(dx, dy)
                dx, dy = dx // g, dy // g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                count[(dx, dy)] = count.get((dx, dy), 0) + 1
            if count:
                best = max(best, max(count.values()) + 1)
        return best
