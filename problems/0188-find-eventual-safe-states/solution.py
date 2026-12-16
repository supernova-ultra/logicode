class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        rev = [[] for _ in range(n)]
        out = [len(g) for g in graph]
        for i, g in enumerate(graph):
            for j in g:
                rev[j].append(i)
        queue = deque(i for i in range(n) if out[i] == 0)
        safe = [False] * n
        while queue:
            j = queue.popleft()
            safe[j] = True
            for i in rev[j]:
                out[i] -= 1
                if out[i] == 0:
                    queue.append(i)
        return [i for i in range(n) if safe[i]]
