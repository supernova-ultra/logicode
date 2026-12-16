import json, random
from collections import deque

random.seed(158)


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
val = lambda: random.randint(0, 10**4)
small = lambda: random.randint(0, 5)
tests = [[3, 2, 3, None, 3, None, 1], [3, 4, 5, 1, 3, None, 1], [4, 1, None, 2, None, 3], [0], [5], [1, 2], [2, 1],
         [2, 1, 3, None, 4], [10, 1, 1, 1, 1, 1, 1], [1, 10, 10, 1, 1, 1, 1]]
for n in [10, 100, 1000, NMAX]:
    tests.append(level_order(random_shape(n, val)))
    tests.append(level_order(random_shape(n, small)))
tests.append(level_order(chain(NMAX, val)))
pattern = iter([[10**4, 1, 1, 10**4][i % 4] for i in range(NMAX)])      # skip two in a row pays
tests.append(level_order(chain(NMAX, lambda: next(pattern), "l")))
tests.append(level_order(zigzag(NMAX, val)))
tests.append(level_order(perfect(13, val)))
tests.append(level_order(perfect(13, lambda: 10**4)))
for t in tests:
    assert 1 <= sum(v is not None for v in t) <= NMAX and all(v is None or 0 <= v <= 10**4 for v in t)
    print(json.dumps({"root": t}))
