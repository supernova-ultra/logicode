import json, random

random.seed(186)
N, V = 5 * 10**4, 10**5
tests = [[4, 2, 1, 3], [-1, 5, 3, 4, 0], [], [1], [2, 1], [1, 2], [3, 3, 3], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5],
         [-V, V, 0, -V, V], [2, 1, 2, 1, 2, 1]]
for n in [7, 10, 100, 1000, N - 1, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
tests.append([random.randint(-3, 3) for _ in range(N)])
tests.append(list(range(N)))                       # already sorted
tests.append(list(range(N, 0, -1)))                # reversed: insertion sort is O(n²)
tests.append([V - (i * 7919) % (2 * V + 1) for i in range(N)])
tests.append([5] * N)
for t in tests:
    assert len(t) <= N and all(-V <= x <= V for x in t)
    print(json.dumps({"head": t}))
