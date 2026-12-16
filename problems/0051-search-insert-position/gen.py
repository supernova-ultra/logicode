import json, random

random.seed(51)
N, V = 10**5, 10**9
tests = [([1], 1), ([1], 0), ([1], 2), ([1, 3, 5, 6], 5), ([1, 3, 5, 6], 2), ([1, 3, 5, 6], 7), ([1, 3, 5, 6], 0),
         ([1, 3], 3), ([1, 3], 2), ([-V, V], 0), ([-V, V], V), ([-V, V], -V), ([V - 1], V)]
for n in [10, 100, 1000, N]:
    a = sorted(random.sample(range(-V, V + 1), n))
    tests.append((a, random.choice(a)))
    tests.append((a, random.randint(-V, V)))
    tests.append((a, a[0] - 1 if a[0] > -V else a[0]))
    tests.append((a, a[-1] + 1 if a[-1] < V else a[-1]))
a = list(range(0, 2 * N, 2))
tests.append((a, 2 * N - 3))
tests.append((a, -1))
for nums, target in tests:
    print(json.dumps({"nums": nums, "target": target}))
