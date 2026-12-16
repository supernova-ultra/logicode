class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        if source == target:
            return 0
        buses_at = defaultdict(list)
        for b, route in enumerate(routes):
            for stop in route:
                buses_at[stop].append(b)
        dist = [0] * len(routes)
        queue = deque()
        for b in buses_at.get(source, []):
            dist[b] = 1
            queue.append(b)
        seen_stop = {source}
        while queue:
            b = queue.popleft()
            for stop in routes[b]:
                if stop == target:
                    return dist[b]
                if stop in seen_stop:
                    continue
                seen_stop.add(stop)
                for nb in buses_at[stop]:
                    if not dist[nb]:
                        dist[nb] = dist[b] + 1
                        queue.append(nb)
        return -1
