import json, random

random.seed(71)
N, V = 10**5, 10**4


def valid_starts(gas, cost):
    n = len(gas)
    p = [0] * (n + 1)
    for i in range(n):
        p[i + 1] = p[i] + gas[i] - cost[i]
    if p[n] < 0:
        return []
    suf = p[:]                      # suf[i] = min(p[i..n])
    for i in range(n - 1, -1, -1):
        suf[i] = min(suf[i], suf[i + 1])
    out, pre = [], float("inf")     # pre = min(p[0..s))
    for s in range(n):
        if suf[s] >= p[s] and p[n] + min(pre, p[s]) >= p[s]:
            out.append(s)
        pre = min(pre, p[s])
    return out


def make(n, lo, hi, total):
    """total: 'zero' (balance exactly 0), 'pos' or 'neg'."""
    for _ in range(1000):
        gas = [random.randint(lo, hi) for _ in range(n)]
        cost = [random.randint(lo, hi) for _ in range(n)]
        diff = sum(gas) - sum(cost)
        if total == "zero":
            k = random.randrange(n)
            fix = cost[k] + diff
            if not 0 <= fix <= V:
                continue
            cost[k] = fix
        if total == "neg" and sum(gas) >= sum(cost):
            continue
        if total == "pos" and sum(gas) <= sum(cost):
            continue
        if total == "neg" or len(valid_starts(gas, cost)) == 1:
            return gas, cost
    raise RuntimeError((n, lo, hi, total))


tests = [([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), ([2, 3, 4], [3, 4, 3]), ([5], [4]), ([4], [5]), ([0], [0]),
         ([1, 0], [0, 1]), ([0, 1], [1, 0]), ([3, 1, 1], [1, 2, 2]), ([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]),
         ([2, 0, 0, 0, 0], [0, 0, 0, 0, 1])]
for n in [10, 100, 1000, N]:
    for kind in ["zero", "pos", "neg"]:
        tests.append(make(n, 0, V, kind))
tests.append(make(N, 0, 3, "zero"))
tests.append(([V] * 10 + [0] * (N - 10), [0] * 10 + [1] * (N - 10)))     # the only start is station 0
tests.append(([0] * (N - 10) + [V] * 10, [1] * (N - 10) + [0] * 10))     # the only start is station N - 10
# The only start is the last station, and every earlier start drives almost the whole circle before it
# fails: "try every start" is O(n²).
tests.append(([1] * (N - 11) + [0] * 10 + [1], [0] * (N - 11) + [9999] * 10 + [0]))
for gas, cost in tests:
    vs = valid_starts(gas, cost)
    assert len(vs) <= 1 and len(gas) == len(cost) <= N, (len(vs), len(gas))
    assert all(0 <= x <= V for x in gas + cost)
    print(json.dumps({"gas": gas, "cost": cost}))
