class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        events = []
        for p, a, b in trips:
            events.append((a, p))
            events.append((b, -p))
        events.sort()          # at equal points, -p sorts before +p: drop-offs first
        load = 0
        for _, change in events:
            load += change
            if load > capacity:
                return False
        return True
