import json, random

random.seed(95)
N = 2 * 10**4
LIM = 2**31 - 1


def fits(a):
    p = 1
    for x in a + [0]:
        if x == 0:
            if p > LIM:
                return False
            p = 1
        else:
            p *= abs(x)
    return True


def segment(length, big):
    # Mostly ±1 with a few larger factors, so the whole segment's product stays within 32 bits.
    while True:
        s = [random.choice([1, -1]) for _ in range(length)]
        for _ in range(big):
            s[random.randrange(length)] = random.choice([-1, 1]) * random.randint(2, 10)
        if fits(s):
            return s


def build(n, seg, big, zero_rate=1.0):
    a = []
    while len(a) < n:
        s = segment(random.randint(1, seg), big)
        run = a[len(a) - a[::-1].index(0):] if 0 in a else a
        if run and not fits(run + s):
            a.append(0)          # the run would overflow: close it with a zero
        a += s
        if random.random() < zero_rate:
            a.append(0)
    a = a[:n]
    assert fits(a)
    return a


tests = [[2, 3, -2, 4], [-2, 0, -1], [-2, 3, -4], [-2], [0], [5], [-1, -1], [-3, -1, -1],
         [0, 2], [2, 0, 3], [-2, -3, 7], [3, -1, 4], [-1, 0, -1], [2, -5, -2, -4, 3], [-10, -10, 10],
         [1, -2, -3, 0, 7, -8, -2], [-4, -3, -2], [6, -3, -10, 0, 2]]
for n in [10, 100, 1000]:
    tests.append(build(n, 8, 3))
    tests.append(build(n, 30, 4, 0.5))
tests.append(build(N, 40, 6))
tests.append(build(N, 300, 8, 0.3))
tests.append([random.choice([1, -1]) for _ in range(N)])
tests.append([-1] * N)
tests.append([0] * N)
tests.append([10] * 9 + [0] * (N - 18) + [-10] * 9)
tests.append([-2] * 30 + [0] + [-1] * (N - 31))          # 30 negatives: product 2^30
tests.append([-2] * 29 + [1] * (N - 29))                 # odd count: drop one end, 2^28
for t in tests:
    assert 1 <= len(t) <= N and all(-10 <= x <= 10 for x in t) and fits(t)
    print(json.dumps({"nums": t}))
