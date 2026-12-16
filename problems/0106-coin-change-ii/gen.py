import json, random

random.seed(106)
LIM = 2**31 - 1


def all_ways(amount, coins):
    w = [1] + [0] * amount
    for c in coins:
        for s in range(c, amount + 1):
            w[s] += w[s - c]
    return w


def ok(amount, coins):
    return max(all_ways(amount, coins)) <= LIM


tests = [(5, [1, 2, 5]), (3, [2]), (10, [10]), (0, [7]), (0, [1, 2]), (1, [2]), (4, [1]), (100, [1, 2]),
         (11, [3, 5]), (7, [2, 4, 6]), (500, [3, 5, 7, 8, 9, 10, 11]), (5000, [5000]), (4999, [5000]),
         (5000, [1, 5000]), (13, [13, 1, 6]), (5000, [2, 3]), (4999, [2, 4, 6, 8])]


def try_add(amount, coins):
    if ok(amount, coins):
        tests.append((amount, coins))
        return True
    return False


# Random cases with a non-zero answer whose counts stay inside 32 bits.
for amount, n, lo, hi in [(50, 5, 1, 30), (300, 8, 5, 200), (1000, 10, 20, 900), (5000, 10, 100, 5000),
                          (5000, 30, 300, 5000), (5000, 300, 600, 5000), (5000, 100, 150, 5000),
                          (2000, 20, 30, 2000), (3000, 6, 7, 400), (5000, 200, 1000, 5000)]:
    for _ in range(1000):
        coins = random.sample(range(lo, hi + 1), n)
        w = all_ways(amount, coins)
        if max(w) <= LIM and w[amount] > 0:
            tests.append((amount, coins))
            break
    else:
        raise SystemExit(f"no case for {amount} {n} {lo}")
tests.append((5000, list(range(4701, 5001))))       # 300 coins, almost all bigger than half
tests.append((5000, [random.randint(1, 4) * 0 + v for v in [7, 13, 29, 101, 251, 499, 997, 2003]]))
tests.append((1, list(range(2, 302))))
tests.append((5000, [4, 3, 2, 1]))                    # about 8.8 * 10^8 ways, close to the limit
tests.append((5000, [5, 11, 17, 23, 29, 31]))
for amount, coins in tests:
    assert 0 <= amount <= 5000 and 1 <= len(coins) <= 300 and len(set(coins)) == len(coins)
    assert all(1 <= c <= 5000 for c in coins) and ok(amount, coins)
    print(json.dumps({"amount": amount, "coins": coins}))
