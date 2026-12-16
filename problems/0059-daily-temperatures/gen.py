import json, random

random.seed(59)
N = 10**5
tests = [[50], [30, 100], [100, 30], [73, 74, 75, 71, 69, 72, 76, 73], [30, 40, 50, 60], [30, 60, 90], [70, 70, 70],
         [55, 38, 53, 81, 61, 93, 97, 32, 43, 78]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(30, 100) for _ in range(n)])
tests.append([100 - i * 70 // N for i in range(N)])                # never warmer: all zeros
tests.append([100 - i * 70 // N for i in range(N - 1)] + [100])   # ... but the last day is hot
tests.append([30 + i * 70 // N for i in range(N)])
tests.append([30] * (N - 1) + [31])                               # everybody waits for the last day
tests.append([random.choice([30, 31]) for _ in range(N)])
for t in tests:
    print(json.dumps({"temperatures": t}))
