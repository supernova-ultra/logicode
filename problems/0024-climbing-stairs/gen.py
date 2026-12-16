import json

# Every n from 1 to 45, the largest first: plain recursion must time out there.
for n in range(45, 0, -1):
    print(json.dumps({"n": n}))
