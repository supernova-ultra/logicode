import json, random

random.seed(21)
H = 2 * 10**4
N = 10**5
tests = [[0], [5], [2, 0, 2], [3, 0, 0, 2, 0, 4], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [5, 0, 5, 0, 5],
         [0, 0, 0], [2, 1, 0, 1, 2], [1, 0, 3, 0, 1], [H, 0, H]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(0, 10) for _ in range(n)])
    tests.append([random.randint(0, H) for _ in range(n)])
tests.append([H] + [0] * (N - 2) + [H])                    # max answer (N-2)*H = 1 999 960 000, still fits in int32
tests.append([H if i % 2 == 0 else 0 for i in range(N)])
tests.append([abs(N // 2 - i) * H // (N // 2) for i in range(N)])     # valley
tests.append([(N // 2 - abs(N // 2 - i)) * H // (N // 2) for i in range(N)])  # mountain: no water
for t in tests:
    print(json.dumps({"height": t}))
