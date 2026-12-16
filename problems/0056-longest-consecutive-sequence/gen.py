import json, random

random.seed(56)
N, V = 10**5, 10**9
tests = [[], [5], [1, 1], [1, 2], [2, 1], [1, 3], [100, 4, 200, 1, 3, 2], [0, 3, 7, 2, 5, 8, 4, 6, 0, 1], [1, 0, 1, 2],
         [-1, 0, 1], [V, V - 1, -V], [9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
t = list(range(-50000, 50000))
random.shuffle(t)
tests.append(t)                                                  # one chain of 10^5
t = list(range(0, 2 * N, 2))
random.shuffle(t)
tests.append(t)                                                  # no two consecutive
t = [0] * (N // 2) + list(range(1, N // 2 + 1))                  # a repeated chain start
random.shuffle(t)
tests.append(t)
chunks = []
for k in range(300):
    start = random.randint(-V, V - 400)
    chunks += list(range(start, start + random.randint(1, 300)))
random.shuffle(chunks)
tests.append(chunks[:N])
for t in tests:
    print(json.dumps({"nums": t}))
