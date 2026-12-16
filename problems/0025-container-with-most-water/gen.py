import json, random

random.seed(25)
H, N = 10**4, 10**5
tests = [[0, 0], [5, 3], [1, 2, 1], [4, 3, 2, 1, 4], [1, 2, 4, 3], [2, 3, 10, 5, 7, 8, 9], [0, 10000, 10000, 0]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(0, H) for _ in range(n)])
tests.append([H] * N)                                   # answer (N-1)*H = 999 990 000
tests.append([min(H, i // 10) for i in range(N)])      # slowly rising
tests.append([min(H, (N - i) // 10) for i in range(N)])  # slowly falling
tests.append([H if i in (0, N - 1) else random.randint(0, 50) for i in range(N)])
tests.append([random.randint(0, 10) for _ in range(N - 2)] + [H, H])
for t in tests:
    print(json.dumps({"height": t}))
