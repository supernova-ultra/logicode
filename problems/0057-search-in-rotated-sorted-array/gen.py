import json, random

random.seed(57)
N, V = 10**5, 10**9


def rotated(n, k=None):
    a = sorted(random.sample(range(-V, V + 1), n))
    k = random.randrange(n) if k is None else k
    return a[k:] + a[:k]


tests = [([1], 1), ([1], 0), ([4, 5, 6, 7, 0, 1, 2], 0), ([4, 5, 6, 7, 0, 1, 2], 3), ([1, 3], 3), ([3, 1], 1),
         ([3, 1], 3), ([3, 1], 2), ([5, 1, 3], 5), ([5, 1, 3], 3), ([2, 3, 4, 5, 1], 1), ([6, 7, 1, 2, 3, 4, 5], 6)]
for n in [2, 3, 10, 100, 1000, N]:
    for k in [0, 1, n // 2, n - 1, None]:
        a = rotated(n, k % n if k is not None else None)
        tests.append((a, random.choice(a)))
        tests.append((a, random.randint(-V, V)))
a = rotated(N)
tests.append((a, a[0]))
tests.append((a, a[-1]))
for nums, target in tests:
    print(json.dumps({"nums": nums, "target": target}))
