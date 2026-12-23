import json, random

random.seed(220)
N, M = 10**4, 10**5
tests = [([7, 2, 5, 10, 8], 2), ([1, 2, 3, 4, 5], 5), ([1, 4, 4], 1), ([0], 1), ([5], 1), ([0, 0, 0], 2), ([1, 4, 4], 3), ([2, 3, 1, 2, 4, 3], 5),
         ([10, 1, 1, 1], 2), ([1, 1, 1, 10], 2)]
for _ in range(22):
    n = random.randint(1, 10)
    tests.append(([random.randint(0, 20) for _ in range(n)], random.randint(1, n)))
big = [random.randint(0, M) for _ in range(N)]
tests += [(big, 1), (big, 2), (big, 100), (big, N // 2), (big, N), ([M] * N, 3), ([0] * (N - 1) + [M], 7), ([random.randint(0, 9) for _ in range(N)], 777),
          (sorted(big), 50)]
for a, k in tests:
    print(json.dumps({"nums": a, "k": k}))
