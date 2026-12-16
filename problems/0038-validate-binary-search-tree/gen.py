import json, random, sys
from collections import deque

random.seed(38)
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


def nodes_with_bounds(root):
    out, st = [], [(root, None, None, None)]
    while st:
        n, lo, hi, side = st.pop()
        if n is None:
            continue
        out.append((n, lo, hi, side))
        st.append((n.l, lo, n.v, 'l'))
        st.append((n.r, n.v, hi, 'r'))
    return out


def valid(root):
    return all((lo is None or n.v > lo) and (hi is None or n.v < hi) for n, lo, hi, _ in nodes_with_bounds(root))


def hide_violation(root, equal=False):
    """Breaks one leaf against a far ancestor's bound, while it still looks right next to its parent."""
    leaves = [(n, lo, hi, s) for n, lo, hi, s in nodes_with_bounds(root)
              if n.l is None and n.r is None and s is not None]
    random.shuffle(leaves)
    for n, lo, hi, side in leaves:
        # A left child only has to be below its parent, so break the lower bound set higher up, and vice versa.
        if side == 'l' and lo is not None and lo > LO:
            n.v = lo if equal else lo - 1
            return root
        if side == 'r' and hi is not None and hi < HI:
            n.v = hi if equal else hi + 1
            return root
    raise RuntimeError('no leaf to break')


def swap_two(root):
    ns = [n for n, *_ in nodes_with_bounds(root)]
    a, b = random.sample(ns, 2)
    a.v, b.v = b.v, a.v
    return root


cases = []  # (level order, expected)


def add(root, expect):
    assert valid(root) == expect
    cases.append(level_order(root))


add(N(0), True)
add(N(HI), True)
add(N(LO), True)
add(inserted([HI, LO]), True)                  # [2147483647, -2147483648]
add(inserted([LO, HI]), True)                  # [-2147483648, null, 2147483647]
t = N(LO); t.l = N(LO); add(t, False)           # equal to parent on the left
t = N(HI); t.r = N(HI); add(t, False)           # equal to parent on the right
t = N(1); t.l = N(1); add(t, False)
add(inserted([2, 1, 3]), True)
t = inserted([5, 4, 6]); t.r.l = N(3); t.r.r = N(7); add(t, False)   # example 3 shape
t = inserted([5, 1, 6]); t.r.l = N(5); add(t, False)                  # equal to a far ancestor
t = N(10); t.l = N(5); t.l.r = N(15); add(t, False)

for n in [10, 100, 1000, 10**4]:
    vals = random.sample(range(-10**9, 10**9), n)
    add(inserted(vals), True)
    add(hide_violation(inserted(vals)), False)
    add(balanced(sorted(vals)), True)
    add(hide_violation(balanced(sorted(vals)), equal=True), False)
vals = sorted(random.sample(range(LO, HI), 10**4 - 2) + [LO, HI])
add(balanced(vals), True)                       # both extremes present
add(swap_two(balanced(vals)), False)
add(inserted(list(range(10**4))), True)          # a right chain
add(inserted(list(range(10**4, 0, -1))), True)   # a left chain
chain = inserted(list(range(10**4)))
cur = chain
while cur.r.r:
    cur = cur.r
cur.r.v = cur.v                                  # the deepest node equals its parent
add(chain, False)

for t in cases:
    print(json.dumps({"root": t}))
