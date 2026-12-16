import json, random
from collections import deque

random.seed(85)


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


V = 1000
NMAX = 10**4
val = lambda: random.randint(-V, V)


def leaf_sums(root):
    out, st = [], [(root, 0)] if root else []
    while st:
        n, s = st.pop()
        s += n.v
        if not n.l and not n.r:
            out.append(s)
        for c in (n.l, n.r):
            if c:
                st.append((c, s))
    return out


def prefix_sums(root):
    out, st = [], [(root, 0)] if root else []
    while st:
        n, s = st.pop()
        s += n.v
        if n.l or n.r:
            out.append(s)
        for c in (n.l, n.r):
            if c:
                st.append((c, s))
    return out


EX = [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]
tests = [(EX, 22), ([1, 2, 3], 5), ([], 0), ([1, 2], 1), ([1, 2], 3), ([1], 1), ([-2, None, -3], -5), ([1, -2, -3, 1, 3, -2, None, -1], -1),
         ([1, 2, None, 3, None, 4, None, 5], 6), (EX, 26), (EX, 18), (EX, 27)]
for n in [10, 100, 1000, NMAX]:
    root = random_shape(n, val)
    t = level_order(root)
    tests.append((t, random.choice(leaf_sums(root))))          # true
    inner = [s for s in prefix_sums(root) if s not in set(leaf_sums(root))]
    if inner:
        tests.append((t, random.choice(inner)))                # a sum that ends at an inner node: false
    tests.append((t, random.randint(-10**7, 10**7)))
root = chain(NMAX, lambda: V)
tests.append((level_order(root), V * NMAX))                    # the deepest possible sum
tests.append((level_order(root), V * (NMAX - 1)))              # stops one node early: false
for t, s in tests:
    assert -10**7 <= s <= 10**7
    print(json.dumps({"root": t, "targetSum": s}))
