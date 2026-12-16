import json, random

random.seed(22)
V = 10**4


def sorted_list(n, lo=-V, hi=V):
    return sorted(random.randint(lo, hi) for _ in range(n))


tests = [
    [[]], [[], []], [[1]], [[2], [1]], [[1, 1, 1], [1, 1]], [[-3, 0, 5], [], [-10, 10]],
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 8, 9], [4, 5, 6], [1, 2, 3]],
]
tests.append([sorted_list(random.randint(0, 10)) for _ in range(10)])
tests.append([sorted_list(random.randint(0, 500)) for _ in range(40)])            # total ≤ 20000
tests.append([sorted_list(2) for _ in range(10**4)])                                # k = 10^4
tests.append([sorted_list(1, 5, 5) for _ in range(10**4)])                          # all equal
tests.append([sorted_list(500) for _ in range(40)])
tests.append([[] for _ in range(10**4 - 1)] + [sorted_list(500)])
for t in tests:
    print(json.dumps({"lists": t}))
