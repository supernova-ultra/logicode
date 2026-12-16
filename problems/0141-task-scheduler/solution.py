class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = [0] * 26
        for t in tasks:
            count[ord(t) - 65] += 1
        f = max(count)
        m = count.count(f)
        return max(len(tasks), (f - 1) * (n + 1) + m)
