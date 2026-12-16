import json, random

random.seed(177)
N = 10**5


def number(n, digits="0123456789"):
    if n == 1:
        return random.choice(digits)
    first = random.choice([d for d in digits if d != "0"] or ["1"])
    return first + "".join(random.choice(digits) for _ in range(n - 1))


tests = [("1432219", 3), ("10200", 1), ("10", 2), ("9", 1), ("0", 1), ("10", 1), ("12345", 2), ("54321", 2),
         ("112", 1), ("1111111", 3), ("100200", 1), ("100200", 2), ("1234567890", 9), ("1173", 2), ("43214321", 4),
         ("10001", 4), ("10001", 1), ("9876543210", 5), ("123456789", 9), ("5337", 2), ("1020304050", 5)]
for n in [10, 100, 1000, N]:
    for frac in [0.01, 0.3, 0.5, 0.9]:
        k = max(1, int(n * frac))
        tests.append((number(n), k))
    tests.append((number(n, "019"), n // 3))
tests.append(("".join(str(i % 9 + 1) for i in range(N)), N // 2))
tests.append(("9" * N, N // 2))
tests.append(("1" + "0" * (N - 1), 1))                      # everything after removal is zeros → "0"
tests.append(("9" + "0" * (N - 2) + "1", 1))                 # "0...01" → "1"
tests.append(("".join(str(9 - i % 10) for i in range(N)), N - 1))
tests.append(("123456789" * (N // 9), N // 3))               # increasing runs: removals come from the ends
tests.append((number(N), N))                                 # remove everything
# k removals at the end of a non-decreasing string: an O(n·k) "find the peak" loop is slow.
tests.append(("1" * (N // 2) + "2" * (N // 2), N // 2))
for s, k in tests:
    assert 1 <= k <= len(s) <= N and s.isdigit() and (s == "0" or s[0] != "0")
    print(json.dumps({"num": s, "k": k}))
