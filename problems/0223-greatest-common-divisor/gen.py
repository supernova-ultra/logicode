import json, random

random.seed(223)
M = 10**9
tests = [(12, 18), (7, 13), (5, 20), (1, 1), (1, M), (M, 1), (M, M), (M, M - 1), (701408733, 433494437), (433494437, 701408733),
         (999999937, 999999937), (999999937, 999999936), (2**29, 2**20), (6, 4), (17, 51), (100, 75)]
for _ in range(10):
    g = random.randint(1, 1000)
    tests.append((g * random.randint(1, M // g), g * random.randint(1, M // g)))
tests += [(random.randint(1, 60), random.randint(1, 60)) for _ in range(8)]
for a, b in dict.fromkeys(tests):
    print(json.dumps({"a": a, "b": b}))
