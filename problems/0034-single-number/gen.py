import json, random

random.seed(34)
V = 3 * 10**4


def make(pairs, single, spread=V):
    vals = random.sample([v for v in range(-spread, spread + 1) if v != single], pairs)
    out = vals + vals + [single]
    random.shuffle(out)
    return out


tests = [[5], [-7], [0], [0, 1, 1], [1, 0, 0], [-1, -1, -2], [V, -V, -V], [-V, V, V],
         [3, 3, 7, 7, 9], [9, 3, 3, 7, 7], [2, 1, 2]]
for n_pairs, spread in [(5, 10), (50, 100), (1000, V), (14999, V)]:
    tests.append(make(n_pairs, random.randint(-spread, spread), spread))
tests.append(make(14999, -V))
tests.append(make(14999, 0))
s = sorted(make(14999, 12345))                      # sorted, the single one in the middle
tests.append(s)
for t in tests:
    print(json.dumps({"nums": t}))
