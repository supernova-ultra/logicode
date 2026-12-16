import json, random

random.seed(19)
MAX = 2**31 - 1
tests = [
    ([1, 3, 4], 6), ([2], 1), ([5], 0), ([3, 7], 11), ([3, 7], 5), ([186, 419, 83, 408], 6249),
    ([2147483647], 2), ([1, 2147483647], 10000), ([9999, 10000], 10000), ([7, 13], 9999),
    ([25, 10, 1], 30), ([5, 10, 25], 9998),
]
for _ in range(8):
    k = random.randint(1, 12)
    coins = random.sample(range(1, 500), k)
    tests.append((coins, random.randint(0, 10**4)))
tests.append((random.sample(range(1, 10**4 + 1), 12), 10**4))
tests.append(([random.randint(10**5, MAX) for _ in range(11)] + [3], 10**4))
for coins, amount in tests:
    print(json.dumps({"coins": coins, "amount": amount}))
