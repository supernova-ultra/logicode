from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        nxt = [[] for _ in range(numCourses)]
        indeg = [0] * numCourses
        for a, b in prerequisites:
            nxt[b].append(a)
            indeg[a] += 1
        q = deque(c for c in range(numCourses) if indeg[c] == 0)
        done = 0
        while q:
            c = q.popleft()
            done += 1
            for a in nxt[c]:
                indeg[a] -= 1
                if indeg[a] == 0:
                    q.append(a)
        return done == numCourses
