import json, random
from collections import deque

random.seed(83)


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


V = 100
NMAX = 10**4
val = lambda: random.randint(-V, V)
tests = [[1, 2, 3, 4, 5], [1, 2], [1], [1, None, 2], [1, 2, 3], [4, -7, -3, None, None, -9, -3, 9, -7, -4, None, 6, None,
         -6, -6, None, None, 0, 6, 5, None, 9, None, None, -1, -4, None, None, None, -2]]
for n in [10, 100, 1000, NMAX]:
    tests.append(level_order(random_shape(n, val)))
tests.append(level_order(chain(NMAX, val)))
tests.append(level_order(zigzag(NMAX, val)))
tests.append(level_order(perfect(13, val)))
# The longest path avoids the root: a short right branch and a deep left subtree with two long arms.
root = N(0)
root.r = N(1)
root.l = N(2)
a, b = root.l, root.l
for _ in range(3000):
    a.l = N(val())
    a = a.l
    b.r = N(val())
    b = b.r
tests.append(level_order(root))
for t in tests:
    assert 1 <= sum(x is not None for x in t) <= NMAX
    print(json.dumps({"root": t}))
