import json, random

random.seed(94)
N = 10**5
tests = [[2, 3, 2], [1, 2, 3, 1], [1, 2, 3], [5], [0], [1, 2], [7, 7], [0, 0, 0],
         [5, 1, 1, 5],                      # a plain row would take both 5s; the circle forbids it
         [9, 1, 1, 9, 1], [1, 9, 1, 9, 1, 9], [2, 7, 9, 3, 1], [200, 3, 140, 20, 10],
         [1000, 0, 0, 1000], [4, 1, 2, 7, 5, 3, 1]]
for n in [10, 100, 1000]:
    for _ in range(3):
        tests.append([random.randint(0, 1000) for _ in range(n)])
tests.append([1000] * N)                    # even n: half the houses
tests.append([1000] * (N - 1))              # odd n: the ends clash
tests.append([random.randint(0, 1000) for _ in range(N)])
tests.append([1000 if i % 2 == 0 else 0 for i in range(N - 1)])     # odd n, both ends rich
tests.append([i % 1001 for i in range(N)])
tests.append([0] * N)
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= 1000 for x in t)
    print(json.dumps({"nums": t}))
