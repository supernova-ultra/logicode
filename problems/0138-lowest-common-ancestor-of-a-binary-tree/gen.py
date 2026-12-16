import json, random
from collections import deque

random.seed(138)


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


NMAX = 10**4


def distinct(n):
    it = iter(random.sample(range(-10**9, 10**9 + 1), n))
    return lambda: next(it)


def depth_map(root):
    d, st = {root: 0}, [root]
    while st:
        n = st.pop()
        for c in (n.l, n.r):
            if c:
                d[c] = d[n] + 1
                st.append(c)
    return d


def pairs(root, k):
    nodes = all_nodes(root)
    out = [tuple(x.v for x in random.sample(nodes, 2)) for _ in range(k)]
    x = random.choice([n for n in nodes if n.l or n.r])
    out.append((random.choice([n for n in all_nodes(x) if n is not x]).v, x.v))      # descendant first
    d = depth_map(root)
    deep = sorted(nodes, key=lambda n: -d[n])[:2]                                     # the two deepest nodes
    out.append((deep[0].v, deep[1].v))
    return out


EX = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
tests = [(EX, 5, 1), (EX, 5, 4), ([1, 2], 1, 2), (EX, 7, 4), (EX, 6, 4), (EX, 0, 8), (EX, 7, 8), (EX, 4, 3),
         ([1, 2], 2, 1), ([-1, 0, 3, -2, 4, None, None, 8], 8, 4), ([5, 3, 9], 9, 3)]
for n in [10, 100, 1000, NMAX]:
    r = random_shape(n, distinct(n))
    tests += [(level_order(r), a, b) for a, b in pairs(r, 2)]
for maker in [lambda: chain(NMAX, distinct(NMAX)), lambda: zigzag(NMAX, distinct(NMAX))]:
    r = maker()
    lo = level_order(r)
    vals = [n.v for n in all_nodes(r)]
    d = depth_map(r)
    by_depth = sorted(all_nodes(r), key=lambda n: d[n])
    tests.append((lo, by_depth[-1].v, by_depth[-2].v))
    tests.append((lo, by_depth[-1].v, by_depth[0].v))
# Two long arms from a node near the top: the answer is high up, both targets are deep.
it = distinct(NMAX)
root = N(it())
root.r = N(it())
a = b = root.r
for _ in range(4990):
    a.l = N(it()); a = a.l
    b.r = N(it()); b = b.r
tests.append((level_order(root), a.v, b.v))
r = perfect(13, distinct(2**13 - 1))
tests += [(level_order(r), a, b) for a, b in pairs(r, 2)]
for t, a, b in tests:
    vals = [v for v in t if v is not None]
    assert 2 <= len(vals) <= NMAX and len(set(vals)) == len(vals) and a != b and a in vals and b in vals
    print(json.dumps({"root": t, "p": a, "q": b}))
