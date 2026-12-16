import json, random

random.seed(87)


def number(length):
    if length == 1:
        return [random.randint(0, 9)]
    return [random.randint(0, 9) for _ in range(length - 1)] + [random.randint(1, 9)]


tests = [([2, 4, 3], [5, 6, 4]), ([0], [0]), ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]), ([5], [5]), ([1, 8], [0]),
         ([0], [7, 3]), ([9], [1, 9, 9, 9, 9]), ([1], [9] * 100)]
for a, b in [(3, 3), (10, 5), (50, 50), (100, 100), (100, 1), (1, 100), (99, 100)]:
    tests.append((number(a), number(b)))
tests.append(([9] * 100, [9] * 100))                       # a carry through every place, one extra digit
tests.append(([0] * 99 + [1], [0] * 99 + [9]))             # 10^99 + 9·10^99: the carry only at the very end
tests.append(([9] * 18 + [9], [1]))                         # 10^19: does not fit in a signed 64-bit integer
for a, b in tests:
    assert 1 <= len(a) <= 100 and 1 <= len(b) <= 100 and (len(a) == 1 or a[-1]) and (len(b) == 1 or b[-1])
    print(json.dumps({"l1": a, "l2": b}))
