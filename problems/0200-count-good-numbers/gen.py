import json, random

random.seed(200)
L = 10**15
tests = [1, 4, 50, 2, 3, 5, 10, 11, 31, 32, 33, 63, 64, 65, 999, 10**5, 10**6 + 1, 10**9 + 6, 10**9 + 7, 2 * (10**9 + 6), 2**31 - 1,
         2**31, 2**32 + 1, 10**12, 10**15 - 1, L, 806166225460393, 2**49, 2**49 + 1]
tests += [random.randint(1, 100) for _ in range(10)] + [random.randint(1, L) for _ in range(20)]
for n in dict.fromkeys(tests):
    assert 1 <= n <= L
    print(json.dumps({"n": n}))
