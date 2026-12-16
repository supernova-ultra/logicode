class Solution:
    def minimumSemesters(self, n: int, relations: List[List[int]]) -> int:
        out = [[] for _ in range(n + 1)]
        indeg = [0] * (n + 1)
        for a, b in relations:
            out[a].append(b)
            indeg[b] += 1
        layer = [v for v in range(1, n + 1) if indeg[v] == 0]
        taken = 0
        semesters = 0
        while layer:
            semesters += 1
            taken += len(layer)
            nxt = []
            for u in layer:
                for v in out[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        nxt.append(v)
            layer = nxt
        return semesters if taken == n else -1
