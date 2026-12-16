import json, random

random.seed(152)
L = 2000


def num(n):
    if n == 1:
        return str(random.randint(0, 9))
    return str(random.randint(1, 9)) + "".join(random.choice("0123456789") for _ in range(n - 1))


tests = [("2", "3"), ("123", "456"), ("0", "52"), ("52", "0"), ("0", "0"), ("1", "1"), ("9", "9"), ("99", "99"),
         ("1", "123456789"), ("10", "10"), ("100000", "100000"), ("999999999999", "999999999999"),
         ("123456789", "987654321"), ("2147483647", "2147483647"), ("9" * 20, "9" * 20), ("1" + "0" * 30, "7")]
for a, b in [(5, 5), (20, 3), (50, 50), (200, 300), (1000, 1), (1, 1000), (1500, 1500), (L, L), (L, 7)]:
    tests.append((num(a), num(b)))
tests.append(("9" * L, "9" * L))
tests.append(("1" + "0" * (L - 1), "1" + "0" * (L - 1)))
tests.append(("0", "9" * L))
for a, b in tests:
    for x in (a, b):
        assert 1 <= len(x) <= L and x.isdigit() and (x == "0" or x[0] != "0")
    print(json.dumps({"num1": a, "num2": b}))
