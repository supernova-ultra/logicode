import json, random

random.seed(159)
N, T = 10**5, 10**9


def rnd(n, t, maxlen):
    out = []
    for _ in range(n):
        s = random.randint(0, t - 1)
        out.append([s, min(t, s + random.randint(1, maxlen))])
    return out


tests = [[[0, 30], [5, 10], [15, 20]], [[7, 10], [2, 4]], [[1, 5], [5, 10]], [[1, 2]], [[1, 5], [1, 5]],
         [[1, 10], [2, 3], [3, 4], [4, 5]], [[0, 1], [1, 2], [2, 3], [0, 3]], [[5, 8], [6, 8]],
         [[9, 10], [4, 9], [4, 17]], [[2, 15], [36, 45], [9, 29], [16, 23], [4, 9]], [[0, 10**9]]]
for n in [10, 100, 1000, N]:
    for t, ml in [(100, 10), (T, 10**6), (T, T)]:
        tests.append(rnd(n, t, ml))
tests.append([[i, i + 1] for i in range(N)])                     # touching chain: 1 room
tests.append([[0, T]] * N)                                        # all overlap: N rooms
tests.append([[i, T - i] for i in range(N)])                     # nested
tests.append([[i // 2, i // 2 + 1] for i in range(N)])           # pairs, touching
for t in tests:
    random.shuffle(t)
    assert 1 <= len(t) <= N and all(0 <= s < e <= T for s, e in t)
    print(json.dumps({"intervals": t}))
