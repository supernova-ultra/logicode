import json, random

random.seed(121)


def num(n):
    return [random.randint(1, 9)] + [random.randint(0, 9) for _ in range(n - 1)]


tests = [[1, 2, 3], [4, 3, 2, 9], [9, 9], [0], [9], [1], [8], [1, 9], [9, 8], [1, 0, 0], [1, 9, 9, 9],
         [2, 1, 4, 7, 4, 8, 3, 6, 4, 7], [9, 2, 2, 3, 3, 7, 2, 0, 3, 6, 8, 5, 4, 7, 7, 5, 8, 0, 7],
         [6, 1, 4, 5, 3, 9, 0, 1, 9, 5, 1, 8, 6, 7, 0, 5, 5, 4, 3]]
for n in [5, 50, 500, 1000]:
    tests.append(num(n))
    tests.append(num(n - min(n - 1, 30)) + [9] * min(n - 1, 30))
tests.append([9] * 1000)
tests.append([1] + [9] * 999)
tests.append([1] + [0] * 999)
for d in tests:
    assert 1 <= len(d) <= 1000 and all(0 <= x <= 9 for x in d) and (d[0] != 0 or d == [0])
    print(json.dumps({"digits": d}))
