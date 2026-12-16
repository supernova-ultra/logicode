import json, random

random.seed(112)
N, V = 10**5, 10**4
tests = [(7, [2, 3, 1, 2, 4, 3]), (4, [1, 4, 4]), (11, [1, 1, 1, 1, 1, 1, 1, 1]), (1, [1]), (2, [1]),
         (5, [5]), (15, [1, 2, 3, 4, 5]), (16, [1, 2, 3, 4, 5]), (11, [1, 2, 3, 4, 5]), (6, [10, 2, 3]),
         (100, [1, 99, 1, 1, 98, 2]), (213, [12, 28, 83, 4, 25, 26, 25, 2, 25, 25, 25, 12])]
for n in [10, 100, 1000]:
    a = [random.randint(1, 100) for _ in range(n)]
    s = sum(a)
    for t in [1, random.randint(1, s), s, s + 1]:
        tests.append((t, a))
big = [random.randint(1, V) for _ in range(N)]
S = sum(big)
for t in [1, V, 10**6, S // 2, S, S + 1, 10**9]:
    tests.append((t, big))
ones = [1] * N
tests.append((N, ones))
tests.append((N // 2, ones))
spike = [1] * N
spike[N // 2] = V
tests.append((V, spike))
tests.append((V + 1, spike))
tests.append((10**9, [V] * N))                     # 10^9 needs the whole array exactly
tests.append((10**9 - 9999, [V] * N))
for t, a in tests:
    assert 1 <= t <= 10**9 and 1 <= len(a) <= N and all(1 <= x <= V for x in a)
    print(json.dumps({"target": t, "nums": a}))
