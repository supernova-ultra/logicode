import json, random
from collections import deque

random.seed(118)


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
NMAX = 10**4
val = lambda: random.randint(-100, 100)
tests = [[1, 2, 3, None, 5, None, 4], [1, 2, 3, 4, None, None, None, 5], [], [1], [1, None, 3], [1, 2],
         [1, 2, 3], [1, 2, 3, 4], [3, 9, 20, None, None, 15, 7], [1, 2, None, 3, None, 4],
         [-100, 100, -100, 100]]
for n in [5, 30, 200, 2000]:
    for _ in range(2):
        tests.append(level_order(random_shape(n, val)))
tests.append(level_order(random_shape(NMAX, val)))
tests.append(level_order(chain(NMAX, val, "l")))           # every node is visible from the right
tests.append(level_order(chain(NMAX, val, "r")))
tests.append(level_order(zigzag(NMAX, val)))
tests.append(level_order(perfect(13, val)))
# A deep left branch under a short right branch.
root = N(val())
root.r = chain(5, val, "r")
root.l = chain(3000, val, "l")
tests.append(level_order(root))
for t in tests:
    assert sum(v is not None for v in t) <= NMAX
    print(json.dumps({"root": t}))
