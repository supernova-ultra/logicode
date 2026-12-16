import json, random

random.seed(54)
N, V = 3000, 10**5
tests = [[0, 0, 0], [0, 1, 1], [-1, 0, 1], [1, 2, 3], [-1, 0, 1, 2, -1, -4], [0, 0, 0, 0], [-2, 0, 1, 1, 2],
         [-1, -1, 2, 2], [3, -2, 1, 0], [-V, 0, V], [-V, V // 2, V // 2], [-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6]]
for n in [10, 100, 1000]:
    tests.append([random.randint(-n, n) for _ in range(n)])
tests.append([random.randint(-V, V) for _ in range(N)])         # few answers
tests.append([random.randint(-200, 200) for _ in range(N)])     # many answers, many duplicates
tests.append([0] * N)
tests.append(list(range(-150, 150)))                            # many distinct answers
tests.append([random.choice([-2, -1, 0, 1, 2]) for _ in range(N)])
for t in tests:
    print(json.dumps({"nums": t}))
