import json, random

random.seed(181)
N, V, MM = 10**5, 10**9, 10**6
tests = [([1, 10, 3, 10, 2], 3, 1), ([1, 10, 3, 10, 2], 3, 2), ([7, 7, 7, 7, 12, 7, 7], 2, 3), ([1000000000, 1000000000], 1, 1),
         ([1, 10, 2, 9, 3, 8, 4, 7, 5, 6], 4, 2), ([5], 1, 1), ([5], 2, 1), ([5], 1000000, 1), ([1, 2, 3], 1, 3),
         ([3, 2, 1], 1, 3), ([1, 1, 2, 1, 1], 2, 2), ([1, 1, 2, 1, 1], 1, 4), ([2, 1, 1, 1, 2], 1, 3),
         ([1, 2, 1, 2, 1], 2, 1), ([V, 1, V, 1, V], 2, 2)]
for n in [10, 100, 1000, N]:
    for v in [5, 1000, V]:
        a = [random.randint(1, v) for _ in range(n)]
        for k in sorted({1, 2, max(1, n // 10), n}):
            m = max(1, n // k // random.choice([1, 2, 3]))
            tests.append((a, m, k))
        tests.append((a, n // 2 + 1, 2))                       # m·k > n → -1
a = [random.randint(1, V) for _ in range(N)]
tests.append((a, MM, N))                                       # m·k = 10^11: overflow in 32 bits → must be -1
tests.append((a, MM, 1))                                       # m > n → -1
tests.append((a, 65536, 65536))                                # m·k = 2^32 wraps to 0 in 32 bits → must be -1
tests.append((a[:65536], 65537, 65536))                        # m·k = 2^32 + 65536 wraps to 65536 = n → must be -1
tests.append((a, 65537, 65535))                                # m·k = 2^32 − 1 → negative in 32 bits → must be -1
tests.append((a, 50000, 2))                                    # every flower needed: answer is max
tests.append(([V - i for i in range(N)], 1, N))
tests.append(([1 + (i % 2) * (V - 1) for i in range(N)], 1, 2))   # alternating 1 and V: needs day V
tests.append(([V] * N, N, 1))
for a, m, k in tests:
    assert 1 <= len(a) <= N and all(1 <= x <= V for x in a) and 1 <= m <= MM and 1 <= k <= len(a)
    print(json.dumps({"bloomDay": a, "m": m, "k": k}))
