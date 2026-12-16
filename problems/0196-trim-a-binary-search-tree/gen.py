import json, random, sys
from collections import deque

random.seed(196)
sys.setrecursionlimit(100000)
LO, HI = -2**31, 2**31 - 1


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


def balanced(vals):
    """BST from sorted distinct values."""
    if not vals:
        return None
    m = len(vals) // 2
    n = N(vals[m])
    n.l, n.r = balanced(vals[:m]), balanced(vals[m + 1:])
    return n


def inserted(vals):
    """BST from inserting values in the given order (random shape), iteratively."""
    root = None
    for v in vals:
        if root is None:
            root = N(v)
            continue
        cur = root
        while True:
            if v < cur.v:
                if cur.l is None:
                    cur.l = N(v)
                    break
                cur = cur.l
            else:
                if cur.r is None:
                    cur.r = N(v)
                    break
                cur = cur.r
    return root




def from_level(vals):
    if not vals:
        return None
    nodes = [None if v is None else N(v) for v in vals]
    kids = deque(nodes[1:])
    for n in nodes:
        if n is None:
            continue
        n.l = kids.popleft() if kids else None
        n.r = kids.popleft() if kids else None
    return nodes[0]


V = 10**4
tests = [([1, 0, 2], 1, 2), ([3, 0, 4, None, 2, None, None, 1], 1, 3), ([5], 6, 9), ([5], 5, 5), ([5], 0, 4),
         ([3, 1, 4, None, 2], 3, 4), ([3, 1, 4, None, 2], 1, 2), ([3, 1, 4, None, 2], 2, 2), ([2, 1, 3], 0, V),
         ([1, None, 2], 2, 4), ([4, 2, 6, 1, 3, 5, 7], 3, 5), ([4, 2, 6, 1, 3, 5, 7], 2, 2), ([4, 2, 6, 1, 3, 5, 7], 8, 9)]
tests = [(level_order(from_level(t)), lo, hi) for t, lo, hi in tests]
for n in [10, 100, 1000, V]:
    vals = random.sample(range(V + 1), n)
    for shape in (inserted(vals), balanced(sorted(vals))):
        lv = level_order(shape)
        s = sorted(vals)
        for lo, hi in [(s[n // 4], s[3 * n // 4]), (s[0], s[0]), (s[-1] + 1 if s[-1] < V else 0, V), (0, V),
                       (random.randint(0, V), V), (0, random.randint(0, V))]:
            if lo > hi:
                lo, hi = hi, lo
            tests.append((lv, lo, hi))
# Deep chains (depth 10^4) — both directions.
up = list(range(V))
tests.append((level_order(inserted(up)), 2500, 7500))
tests.append((level_order(inserted(up[::-1])), 5000, V))
tests.append((level_order(inserted(up)), 9999, 9999))
# Zigzag: alternating values make the removed part sit between kept nodes.
zz = []
lo_, hi_ = 0, V
while lo_ <= hi_ and len(zz) < 5000:
    zz.append(lo_); zz.append(hi_); lo_ += 1; hi_ -= 1
tests.append((level_order(inserted(zz)), 2000, 8000))
tests.append((level_order(inserted(zz)), 0, 1000))
for t, lo, hi in tests:
    assert t and t[-1] is not None and 1 <= sum(x is not None for x in t) <= V and 0 <= lo <= hi <= V
    assert all(0 <= x <= V for x in t if x is not None)
    print(json.dumps({"root": t, "low": lo, "high": hi}))
