import json, random

random.seed(216)
tests = [("11", "1"), ("1010", "1011"), ("0", "0"), ("1", "1"), ("0", "1"), ("1", "111"), ("1111", "1111"), ("100", "110010")]


def num(n):
    return "1" + "".join(random.choice("01") for _ in range(n - 1))


for _ in range(15):
    tests.append((num(random.randint(1, 10)), num(random.randint(1, 10))))
N = 10**4
tests += [(num(64), num(64)), ("1" * 63, "1"), ("1" * 32, "1" * 32), (num(N), num(N)), ("1" * N, "1"), ("1", "1" * N), ("1" * N, "1" * N), (num(N), num(17))]
for a, b in tests:
    print(json.dumps({"a": a, "b": b}))
