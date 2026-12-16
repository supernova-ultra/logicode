import json, random

random.seed(145)
N, V = 10**5, 10**5


def reachable(a):
    far = 0
    for i, x in enumerate(a):
        if i > far:
            return False
        far = max(far, i + x)
    return True


def rnd(n, v):
    while True:
        a = [random.randint(0, v) for _ in range(n)]
        if reachable(a):
            return a
        a = [max(x, 1) for x in a]
        if reachable(a):
            return a


tests = [[2, 3, 1, 1, 4], [2, 3, 0, 1, 4], [0], [1], [1, 0], [5, 0], [1, 1, 1, 1], [1, 2, 3], [3, 0, 0, 0],
         [2, 0, 2, 0, 1], [1, 2, 1, 1, 1], [4, 1, 1, 3, 1, 1, 1], [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 0]]
for n in [10, 100, 1000, N]:
    for v in [2, 10, 1000, V]:
        tests.append(rnd(n, v))
tests.append([1] * N)                                   # n − 1 jumps
tests.append([V] * N)
tests.append([random.randint(N // 2, V) for _ in range(N)])
tests.append([N - 1 - i for i in range(N)])                          # every cell reaches the end
tests.append([N // 1000 + 1 if i % 100 == 0 else 1 for i in range(N)])
tests.append([1] * (N // 2) + [V] * (N // 2))
# Greedy-by-farthest-single-jump trap: jumping as far as possible lands on a dead-ish cell.
trap = []
while len(trap) < N - 10:
    trap += [3, 1, 2, 1]
trap = trap[:N - 1] + [0]
tests.append(trap)
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= V for x in t) and reachable(t)
    print(json.dumps({"nums": t}))
