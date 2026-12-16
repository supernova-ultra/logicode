import json, random
from collections import deque

random.seed(136)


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
val = lambda: random.randint(-100, 100)


def mirror(n):
    if n is None:
        return None
    m = N(n.v)
    m.l, m.r = mirror(n.r), mirror(n.l)
    return m


def sym(half):
    root = N(val())
    root.l, root.r = half, mirror(half)
    return root


def broken(half, how):
    root = sym(half)
    nodes = all_nodes(root.r)
    x = random.choice(nodes)
    if how == "value":
        x.v = 3 if x.v != 3 else 4
    elif how == "leaf":
        leaves = [n for n in nodes if not n.l and not n.r and n is not root.r]
        y = random.choice(leaves)
        parent = next(p for p in all_nodes(root) if p.l is y or p.r is y)
        if parent.l is y:
            parent.l = None
        else:
            parent.r = None
    else:                                  # the right half copies the left one instead of mirroring it
        root.r = mirror(mirror(half))
    return root


tests = [[1, 2, 2, 3, 4, 4, 3], [1, 2, 2, None, 3, None, 3], [1], [1, 2], [1, 2, 2], [1, 2, 3], [1, None, 2],
         [1, 2, 2, 2, None, 2], [1, 2, 2, 3, None, None, 3], [5, 4, 4, None, 1, 1], [1, 0], [0, 1, 1, 2, 3, 3, 2],
         [1, 2, 2, None, 3, 3]]
for n in [10, 100, 1000, 4999]:
    for v in [small, val]:
        tests.append(level_order(sym(random_shape(n, v))))
for n in [10, 100, 1000, 4999]:
    for how in ["value", "leaf", "copy"]:
        tests.append(level_order(broken(random_shape(n, small), how)))
tests.append(level_order(sym(chain(4999, small, "l"))))       # a wide "V": depth 5000
tests.append(level_order(broken(chain(4999, small, "l"), "value")))
tests.append(level_order(sym(perfect(12, lambda: 7))))
tests.append(level_order(broken(perfect(12, lambda: 7), "leaf")))
for t in tests:
    assert 1 <= sum(v is not None for v in t) <= 10**4
    assert all(v is None or -100 <= v <= 100 for v in t)
    print(json.dumps({"root": t}))
