class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        INF = float("inf")
        dist = [INF] * n
        in_tree = [False] * n
        dist[0] = 0
        total = 0
        for _ in range(n):
            u, best = -1, INF
            for v in range(n):
                if not in_tree[v] and dist[v] < best:
                    u, best = v, dist[v]
            in_tree[u] = True
            total += best
            ux, uy = xs[u], ys[u]
            for v in range(n):
                if not in_tree[v]:
                    d = abs(ux - xs[v]) + abs(uy - ys[v])
                    if d < dist[v]:
                        dist[v] = d
        return total
