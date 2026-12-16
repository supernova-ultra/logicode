import json, random
from collections import deque

random.seed(61)
V = 10**4


class N:
    def __init__(self, v):
        self.v, self.l, self.r = v, None, None


def level_order(root):
    out, q = [], deque([root])
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
            continue
        out.append(n.v)
        q.append(n.l)
        q.append(n.r)
    while out and out[-1] is None:
        out.pop()
    return out


def inserted(vals):
    root = None
    for v in vals:
        if root is None:
            root = N(v)
            continue
        cur = root
        while True:
            side = 'l' if v < cur.v else 'r'
            nxt = getattr(cur, side)
            if nxt is None:
                setattr(cur, side, N(v))
                break
            cur = nxt
    return root


tests = [([3, 1, 4, None, 2], 1), ([5, 3, 6, 2, 4, None, None, 1], 3), ([1], 1), ([2, 1], 2), ([1, None, 2], 1),
         ([2, 1, 3], 3)]
for n in [10, 100, 1000, 10**4]:
    vals = random.sample(range(V + 1), n)
    t = level_order(inserted(vals))
    for k in sorted({1, n, random.randint(1, n)}):
        tests.append((t, k))
t = level_order(inserted(list(range(10**4))))              # a right chain
tests += [(t, 1), (t, 10**4)]
t = level_order(inserted(list(range(10**4, 0, -1))))        # a left chain
tests += [(t, 1), (t, 10**4)]
for root, k in tests:
    print(json.dumps({"root": root, "k": k}))
