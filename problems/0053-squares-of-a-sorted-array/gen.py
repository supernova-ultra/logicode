import json, random

random.seed(53)
N, V = 10**5, 10**4
tests = [[0], [-1], [5], [-4, -1, 0, 3, 10], [-7, -3, 2, 3, 11], [-5, -3, -1], [1, 2, 3], [-2, 2], [-V, V],
         [-V, -V, 0, V, V], [-1, 0, 0, 1]]
for n in [10, 100, 1000, N]:
    tests.append(sorted(random.randint(-V, V) for _ in range(n)))
tests.append(sorted(random.randint(-V, -1) for _ in range(N)))
tests.append(sorted(random.randint(1, V) for _ in range(N)))
tests.append([-V] * (N // 2) + [V] * (N // 2))
for t in tests:
    print(json.dumps({"nums": t}))
