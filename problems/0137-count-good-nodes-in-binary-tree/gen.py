import json, random
from collections import deque

random.seed(137)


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


V = 10**4
NMAX = 10**4
val = lambda: random.randint(-V, V)
small = lambda: random.randint(0, 3)
inc = iter(range(-V, V))
tests = [[3, 1, 4, 3, None, 1, 5], [3, 3, None, 4, 2], [1], [2, 1, 3], [1, 1, 1], [-1, -2, -1], [5, 4, 6, 5, 4, 6, 7],
         [9, None, 3, 6], [-10000, 10000], [10000, -10000]]
for n in [10, 100, 1000, NMAX]:
    tests.append(level_order(random_shape(n, val)))
    tests.append(level_order(random_shape(n, small)))
tests.append(level_order(chain(NMAX, lambda: next(inc))))                         # increasing: every node is good
dec = iter(range(V, -V, -1))
tests.append(level_order(chain(NMAX, lambda: next(dec), "l")))                    # decreasing: only the root
tests.append(level_order(zigzag(NMAX, lambda: 7)))                                # all equal: all good
tests.append(level_order(perfect(13, val)))
walk = iter([random.randint(-50, 50) + i // 3 for i in range(NMAX)])            # a noisy rising path
tests.append(level_order(chain(NMAX, lambda: next(walk))))
for t in tests:
    assert 1 <= sum(v is not None for v in t) <= NMAX
    assert all(v is None or -V <= v <= V for v in t)
    print(json.dumps({"root": t}))
