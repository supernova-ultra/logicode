import json, random

random.seed(183)
N, V = 5 * 10**4, 10**6
tests = [[1, 2, 3, 4, 5], [2, 1, 3, 5, 6, 4, 7], [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4], [2, 2, 1, 1], [5, 4, 3, 2, 1, 0],
         [1, 1, 1], [-V, V]]
for n in [5, 10, 101, 1000, N - 1, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
tests.append([i % 2 for i in range(N)])            # values 0/1 alternate: a value-based split would also "work"
tests.append([(i + 1) % 2 for i in range(N)])
tests.append([random.choice([1, 3, 5]) for _ in range(1000)])  # odd values everywhere: value parity is useless
for t in tests:
    assert len(t) <= N and all(-V <= x <= V for x in t)
    print(json.dumps({"head": t}))
