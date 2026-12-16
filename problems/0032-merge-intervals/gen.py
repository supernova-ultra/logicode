import json, random

random.seed(32)
V = 10**4


def rand_intervals(n, max_len):
    out = []
    for _ in range(n):
        s = random.randint(0, V)
        out.append([s, min(V, s + random.randint(0, max_len))])
    return out


tests = [[[1, 1]], [[0, 0], [0, 0]], [[1, 10], [2, 3]], [[2, 3], [1, 10]], [[1, 2], [3, 4]], [[3, 4], [1, 2]],
         [[1, 4], [0, 0]], [[1, 4], [0, 1]], [[5, 6], [1, 2], [2, 5]], [[0, 10000]],
         [[1, 3], [5, 7], [9, 11], [2, 10]]]
tests.append(rand_intervals(10, 3))
tests.append(rand_intervals(100, 50))
tests.append(rand_intervals(10000, 0))
tests.append(rand_intervals(10000, 3))
tests.append(rand_intervals(10000, 1000))
tests.append([[i, i] for i in range(0, 10000, 2)] + [[i, i + 1] for i in range(1, 9999, 4)])
nested = [[i, V - i] for i in range(5000)]
random.shuffle(nested)
tests.append(nested)
for t in tests:
    print(json.dumps({"intervals": t}))
