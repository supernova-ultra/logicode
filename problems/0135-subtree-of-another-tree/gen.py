import json, random
from collections import deque

random.seed(135)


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


def random_shape(n, value):
    """A random binary tree with n nodes; value() gives each node's value."""
    if n == 0:
        return None
    root = N(value())
    slots = [(root, 0), (root, 1)]
    for _ in range(n - 1):
        k = random.randrange(len(slots))
        parent, side = slots[k]
        slots[k] = slots[-1]
        slots.pop()
        c = N(value())
        if side == 0:
            parent.l = c
        else:
            parent.r = c
        slots += [(c, 0), (c, 1)]
    return root


def chain(n, value, side="r"):
    root = cur = N(value())
    for _ in range(n - 1):
        nxt = N(value())
        setattr(cur, side, nxt)
        cur = nxt
    return root


def zigzag(n, value):
    root = cur = N(value())
    for i in range(n - 1):
        nxt = N(value())
        setattr(cur, "l" if i % 2 else "r", nxt)
        cur = nxt
    return root


def perfect(depth, value):
    if depth == 0:
        return None
    n = N(value())
    n.l, n.r = perfect(depth - 1, value), perfect(depth - 1, value)
    return n


def all_nodes(root):
    out, st = [], [root]
    while st:
        n = st.pop()
        if n:
            out.append(n)
            st += [n.l, n.r]
    return out


import sys
sys.setrecursionlimit(100000)
small = lambda: random.randint(0, 2)


def copy(n):
    if n is None:
        return None
    c = N(n.v)
    c.l, c.r = copy(n.l), copy(n.r)
    return c


def size(n):
    return len(all_nodes(n))


def spoil(t):
    """Changes the copy a little: a value, or one extra leaf."""
    nodes = all_nodes(t)
    x = random.choice(nodes)
    if random.random() < 0.5:
        x.v = 3
    else:
        leaves = [n for n in nodes if not n.l or not n.r]
        y = random.choice(leaves)
        if not y.l:
            y.l = N(small())
        else:
            y.r = N(small())
    return t


def pick(root, lo, hi):
    cands = [n for n in all_nodes(root) if lo <= size(n) <= hi]
    return random.choice(cands)


EX1, EX2 = [3, 4, 5, 1, 2], [3, 4, 5, 1, 2, None, None, None, None, 0]
tests = [(EX1, [4, 1, 2]), (EX2, [4, 1, 2]), ([12], [2]), ([1, 1], [1]), ([1], [1]), ([1, 2, 3], [1, 2]),
         ([2, 2, None, 2], [2, 2]), ([1, 2, 3], [2]), ([1, None, 2], [2, 3]), (EX1, EX1), ([4, 1, 2], EX1),
         ([1, 2, None, 3], [2, None, 3]), ([3, 4, 5, 1, None, 2], [3, 1, 2])]
for n in [30, 300, 2000, 2000]:
    root = random_shape(n, small)
    tests.append((level_order(root), level_order(copy(pick(root, 3, 1000)))))
    tests.append((level_order(root), level_order(spoil(copy(pick(root, 3, 1000))))))
# Long chains of equal values: the naive O(n · m) check does its full work.
a = chain(2000, lambda: 1)
b = chain(1000, lambda: 1)
tests.append((level_order(a), level_order(b)))
b = chain(1000, lambda: 1)
last = all_nodes(b)
deep = b
while deep.r:
    deep = deep.r
deep.v = 2
tests.append((level_order(a), level_order(b)))
tests.append((level_order(chain(2000, lambda: 1, "l")), level_order(chain(999, lambda: 1, "r"))))
for r, s in tests:
    assert 1 <= sum(v is not None for v in r) <= 2000 and 1 <= sum(v is not None for v in s) <= 1000
    print(json.dumps({"root": r, "subRoot": s}))
