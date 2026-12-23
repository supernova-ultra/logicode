import json, random

random.seed(232)
def rnd(m, n, p): return [[int(random.random() < p) for _ in range(n)] for _ in range(m)]
tests = [[[0, 1, 0], [0, 1, 0], [0, 1, 0]], [[1, 1], [1, 0]], [[1]], [[0]], [[1, 1, 1]], [[1], [1], [1], [1]], [[1, 1], [1, 1]],
         [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]], [[1] * 4 for _ in range(4)], [[0, 0], [0, 0]]]
for _ in range(12):
    tests.append(rnd(random.randint(1, 6), random.randint(1, 6), random.choice((0.3, 0.5, 0.7))))
tests += [rnd(100, 100, 0.35), rnd(100, 100, 0.6), [[1] * 100 for _ in range(100)], rnd(1, 100, 0.6), rnd(100, 2, 0.5)]
for b in tests:
    print(json.dumps({"board": b}))
