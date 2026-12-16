import json, random

random.seed(123)
N, T, S = 10**5, 10**6, 10**6


def case(n, target, smax):
    pos = random.sample(range(target), n)
    return (target, pos, [random.randint(1, smax) for _ in range(n)])


tests = [(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), (10, [3], [3]), (100, [0, 2, 4], [4, 2, 1]),
         (10, [0, 4, 2], [2, 1, 3]), (10, [6, 8], [3, 2]), (10, [0, 5], [2, 1]),   # meet exactly at target
         (10, [0, 5], [3, 1]), (10, [0, 5], [1, 1]), (1, [0], [1]), (13, [10, 2, 5, 7, 4, 6, 11], [7, 5, 10, 5, 9, 4, 1]),
         (20, [6, 2, 17], [3, 9, 2])]
for n in [5, 50, 1000]:
    tests.append(case(n, 1000 + n, 10))
    tests.append(case(n, T, S))
tests.append(case(N, T, S))
tests.append(case(N, T, 3))
pos = list(range(N))
tests.append((T, pos, [1] * N))                                  # same speed: nobody meets
tests.append((T, pos, list(range(N, 0, -1))))                    # faster behind: …
tests.append((T, pos[::-1], list(range(1, N + 1))))
# Times that differ by a hair: d/s vs (d+1)/(s+1) style pairs, where floats are risky.
p, s = [], []
for k in range(1000):
    p += [T - 999999 + 2 * k, T - 999998 + 2 * k]
    s += [999999, 999998]
tests.append((T, p, s))
for target, pos, sp in tests:
    assert 1 <= len(pos) == len(sp) <= N and len(set(pos)) == len(pos)
    assert all(0 <= x < target for x in pos) and all(1 <= v <= S for v in sp) and 1 <= target <= T
    print(json.dumps({"target": target, "position": pos, "speed": sp}))
