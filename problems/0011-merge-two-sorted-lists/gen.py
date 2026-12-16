import json, random

random.seed(11)
V = 10**5


def sorted_list(n, lo=-V, hi=V):
    return sorted(random.randint(lo, hi) for _ in range(n))


tests = [([1], []), ([], [1]), ([5], [1, 2, 3]), ([1, 2, 3], [4, 5, 6]), ([2, 2, 2], [2, 2]), ([-3, 0, 7], [-5, 0, 8, 9])]
for n, m in [(10, 7), (100, 100), (1000, 1), (5000, 5000), (5000, 0)]:
    tests.append((sorted_list(n), sorted_list(m)))
tests.append((sorted_list(3000, -5, 5), sorted_list(3000, -5, 5)))
for a, b in tests:
    print(json.dumps({"list1": a, "list2": b}))
