import json, random

random.seed(124)
N = 10**4


def rnd(n, v, pos=0.5):
    return [random.randint(1, v) * (1 if random.random() < pos else -1) for _ in range(n)]


tests = [[5, 10, -5], [8, -8], [10, 2, -5], [-2, -1, 1, 2], [1, -1], [-1, 1], [1, -2], [2, -1], [1, 2, 3, -10],
         [1, 2, 3, -2], [5, -5, 5, -5], [-5, 5], [3, 3, -3], [1, -2, -2, -2], [1000, -999, -1000]]
for n in [10, 100, 1000]:
    tests.append(rnd(n, 10))
    tests.append(rnd(n, 1000))
    tests.append(rnd(n, 5, 0.7))
tests.append(rnd(N, 1000))
tests.append(rnd(N, 3))
tests.append(list(range(1, N // 2 + 1)) [:N // 2] + [-1000] * (N // 2))   # every right-mover is eaten
tests.append([1] * (N - 1) + [-2])                                         # one asteroid clears the row
tests.append([1000] + [-1] * (N - 1))
tests.append([-1] * (N // 2) + [1] * (N // 2))
tests.append([7, -7] * (N // 2))
for t in tests:
    t = [min(1000, max(-1000, x)) for x in t]
    assert 2 <= len(t) <= N and all(x != 0 and -1000 <= x <= 1000 for x in t)
    print(json.dumps({"asteroids": t}))
