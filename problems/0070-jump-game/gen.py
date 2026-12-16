import json, random

random.seed(70)
N, V = 10**5, 10**5
tests = [[2, 3, 1, 1, 4], [3, 2, 1, 0, 4], [0], [5], [0, 1], [1, 0], [2, 0, 0], [1, 0, 1], [1, 1, 0, 1],
         [2, 5, 0, 0], [3, 0, 8, 2, 0, 0, 1], [1, 2, 0, 0, 1]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(0, 3) for _ in range(n)])
    tests.append([random.randint(1, 5) for _ in range(n)])
tests.append([1] * N)                                             # one step at a time, true
tests.append([1] * (N // 2) + [0] + [1] * (N // 2 - 1))          # stuck in the middle
t = [V] * N
tests.append(t)                                                   # huge jumps everywhere: O(n·max) is too slow
t = [N - 1 - i for i in range(N)]
t[N - 2] = 0
tests.append(t)                                                   # true on the first cell
t = [max(0, (N - 2) - i) for i in range(N)]                       # every jump lands exactly on N - 2 at most
tests.append(t)
t = [2] * N
for i in range(1, N, 2):
    t[i] = 0
tests.append(t)                                                   # hop over the zeros
t = [2] * N
t[N - 3], t[N - 2] = 0, 0
tests.append(t)
for t in tests:
    print(json.dumps({"nums": t}))
