from collections import deque


class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        seen = set(deadends)
        if "0000" in seen:
            return -1
        seen.add("0000")
        queue = deque([("0000", 0)])
        while queue:
            state, d = queue.popleft()
            if state == target:
                return d
            for i in range(4):
                digit = int(state[i])
                for nd in ((digit + 1) % 10, (digit + 9) % 10):
                    nxt = state[:i] + str(nd) + state[i + 1:]
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, d + 1))
        return -1
