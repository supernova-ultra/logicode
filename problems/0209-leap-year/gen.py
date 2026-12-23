import json, random

random.seed(209)
tests = [2024, 1900, 2000, 1, 4, 100, 400, 9999, 9996, 2100, 2023, 800, 1000, 3600, 2, 8, 200, 9600]
tests += [random.randint(1, 9999) for _ in range(12)] + [100 * random.randint(1, 99) for _ in range(6)]
for y in dict.fromkeys(tests):
    print(json.dumps({"year": y}))
