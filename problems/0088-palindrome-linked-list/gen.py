import json, random

random.seed(88)
N = 10**5
tests = [[1, 2, 2, 1], [1, 2], [1], [1, 1], [1, 2, 1], [1, 2, 3], [1, 0, 0], [3, 1, 2, 1, 3], [1, 2, 3, 2, 2]]
for n in [10, 101, 1000, N, N - 1]:
    half = [random.randint(0, 9) for _ in range(n // 2)]
    mid = [random.randint(0, 9)] if n % 2 else []
    t = half + mid + half[::-1]
    tests.append(t)                                         # a palindrome
    u = t[:]
    k = random.randrange(n // 2)
    u[k] = (u[k] + 1) % 10
    tests.append(u)                                         # one digit off
tests.append([random.randint(0, 9) for _ in range(N)])
tests.append([7] * N)
t = [0] * N
t[N // 2] = 1
tests.append(t)                                             # off-centre in an even list: false
t = [0] * (N - 1)
t[(N - 1) // 2] = 1
tests.append(t)                                             # exactly the middle of an odd list: true
for t in tests:
    print(json.dumps({"head": t}))
