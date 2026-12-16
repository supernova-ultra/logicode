import json, random

random.seed(33)
H, N = 10**4, 10**5
tests = [[0], [7], [2, 4], [4, 2], [1, 1], [0, 0, 0], [6, 2, 5, 4, 5, 1, 6], [2, 1, 2], [5, 4, 1, 2],
         [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [3, 6, 5, 7, 4, 8, 1, 0]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(0, H) for _ in range(n)])
tests.append([H] * N)                                    # answer 10^9
tests.append([i // 10 for i in range(N)])                # increasing
tests.append([(N - i) // 10 for i in range(N)])          # decreasing
tests.append([(N // 2 - abs(N // 2 - i)) // 5 for i in range(N)])  # mountain
tests.append([random.choice([0, H]) for _ in range(N)])
tests.append([random.randint(1, 3) for _ in range(N)])   # many equal heights
for t in tests:
    print(json.dumps({"heights": t}))
