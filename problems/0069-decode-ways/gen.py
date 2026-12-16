import json, random

random.seed(69)
LIMIT = 2**31 - 1


def ways(s):
    a, b = 1, 1 if s[0] != '0' else 0
    for i in range(2, len(s) + 1):
        c = (b if s[i - 1] != '0' else 0) + (a if 10 <= int(s[i - 2:i]) <= 26 else 0)
        a, b = b, c
    return b


tests = ["12", "226", "06", "0", "1", "10", "20", "30", "100", "101", "110", "2101", "11106", "27", "26", "1201234",
         "301", "1123", "230", "99", "10011"]
for n, digits, weights in [(10, "0123456789", None), (50, "0123456789", None), (100, "3456789", None),
                           (100, "0123456789", [1, 2, 2, 3, 3, 3, 3, 3, 3, 3]), (100, "12", None), (100, "1203", None)]:
    for _ in range(200):
        s = "".join(random.choices(digits, weights, k=n))
        if ways(s) <= LIMIT and (ways(s) > 0 or n <= 10):
            tests.append(s)
            break
    else:
        # Too many ways for a fully random string: cut the longest prefix that still fits.
        while ways(s) > LIMIT:
            s = s[:-1]
        tests.append(s)
tests.append("1" * 45)                                          # Fibonacci(46): close to the limit
tests.append("12" * 22 + "7" * 56)
tests.append("10" * 50)                                         # zeros pinned: exactly one way
tests.append("1" * 15 + "0" + "1" * 30)
tests.append("9" * 99 + "0")
for s in tests:
    assert 1 <= len(s) <= 100 and ways(s) <= LIMIT, s
    print(json.dumps({"s": s}))
