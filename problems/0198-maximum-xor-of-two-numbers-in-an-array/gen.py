import json, random

random.seed(198)
N, V = 2 * 10**5, 2**31 - 1
tests = [[3, 10, 5, 25, 2, 8], [14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70], [7], [0], [0, 0], [V], [0, V], [V, V],
         [1, 2], [8, 10, 2], [2**30, 2**30 - 1], [2**30, 2**30 + 1, 2**30 + 2], [5, 5, 5, 5]]
for _ in range(30):
    n = random.randint(1, 10)
    tests.append([random.randint(0, 63) for _ in range(n)])
for n in [100, 5000, N]:
    tests.append([random.randint(0, V) for _ in range(n)])
    tests.append([random.randint(0, 1000) for _ in range(n)])
# All numbers share the top bit and a long common prefix — "max xor with the max element" fails.
tests.append([2**30 + random.randint(0, 2**10) for _ in range(N)])
big = [2**30 | (random.getrandbits(29) << 1) for _ in range(N - 2)] + [0b0101 << 27, 2**30 + 5]
random.shuffle(big)
tests.append(big)
# A planted best pair hidden among numbers with a fixed top half.
base = [(0x5A5A << 15) | random.getrandbits(15) for _ in range(N - 2)]
a = random.getrandbits(31)
base += [a, a ^ (2**31 - 1)]
random.shuffle(base)
tests.append(base)
tests.append(list(range(N)))
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= V for x in t)
    print(json.dumps({"nums": t}))
