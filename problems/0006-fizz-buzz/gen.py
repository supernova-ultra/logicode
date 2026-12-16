import json

for n in [1, 2, 3, 4, 10, 30, 31, 99, 1000, 9999, 10000]:
    print(json.dumps({"n": n}))
