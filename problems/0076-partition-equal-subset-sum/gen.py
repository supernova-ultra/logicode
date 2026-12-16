import json, random

random.seed(76)


def can(nums):
    t = sum(nums)
    if t % 2:
        return False
    r = 1
    for x in nums:
        r |= r << x
    return (r >> (t // 2)) & 1 == 1


tests = [[1, 5, 11, 5], [1, 2, 3, 5], [1], [2, 2], [1, 2], [100, 100], [1, 1, 1, 1], [3, 3, 3, 4, 5],
         [1, 2, 5], [2, 2, 1, 1], [14, 9, 8, 4, 3, 2], [3, 3, 2, 2, 2]]   # the last one beats greedy
for n in [5, 20, 50, 200]:
    for _ in range(3):
        tests.append([random.randint(1, 100) for _ in range(n)])
# Even totals that still cannot be split.
tests.append([100] * 199 + [2])                                      # half is 9951: no multiple of 100 plus 0 or 2
tests.append([2] * 100 + [99, 1])
t = [random.choice(range(2, 101, 2)) for _ in range(199)]
t.append(1)
t.append(1) if sum(t) % 2 else None
tests.append(t[:200])
tests.append([99] * 199 + [1])                                       # total 19702, half 9851: 99·k + 1
tests.append([100] * 200)
tests.append([1] * 200)
odd_heavy = [random.choice([97, 99]) for _ in range(198)] + [2, 4]
tests.append(odd_heavy)
for t in tests:
    assert 1 <= len(t) <= 200 and all(1 <= x <= 100 for x in t)
    print(json.dumps({"nums": t}))
