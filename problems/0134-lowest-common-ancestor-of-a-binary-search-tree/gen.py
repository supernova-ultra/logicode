import json, random
from collections import deque

random.seed(134)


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


V = 10**9


def bst(keys):
    """Inserts keys in the given order."""
    root = None
    for k in keys:
        if root is None:
            root = N(k)
            continue
        cur = root
        while True:
            side = "l" if k < cur.v else "r"
            nxt = getattr(cur, side)
            if nxt is None:
                setattr(cur, side, N(k))
                break
            cur = nxt
    return root


def chain_of(ks, side):
    root = cur = N(ks[0])
    for k in ks[1:]:
        setattr(cur, side, N(k))
        cur = getattr(cur, side)
    return root


def keys(n, lo=-V, hi=V):
    return random.sample(range(lo, hi + 1), n)


def pick_pairs(root, k):
    vals = [n.v for n in all_nodes(root)]
    out = []
    for _ in range(k):
        a, b = random.sample(vals, 2)
        out.append((a, b))
    # a node and one of its descendants
    node = random.choice(all_nodes(root))
    desc = [n.v for n in all_nodes(node) if n is not node]
    if desc:
        out.append((node.v, random.choice(desc)))
    return out


EX = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
tests = [(EX, 2, 8), (EX, 2, 4), ([2, 1], 2, 1), (EX, 3, 5), (EX, 0, 5), (EX, 7, 9), (EX, 9, 7), (EX, 3, 9),
         ([1, None, 2], 1, 2), ([2, 1, 3], 1, 3)]
for n in [5, 50, 1000, 10**4, 10**4]:
    r = bst(keys(n))
    lo = level_order(r)
    for a, b in pick_pairs(r, 2):
        tests.append((lo, a, b))
chain_keys = sorted(keys(10**4))
r = chain_of(chain_keys, "r")                         # a right chain: height 10^4
lo = level_order(r)
tests.append((lo, chain_keys[-1], chain_keys[-2]))   # deepest pair
tests.append((lo, chain_keys[0], chain_keys[-1]))
r = chain_of(sorted(keys(10**4), reverse=True), "l")
vals = sorted(n.v for n in all_nodes(r))
tests.append((level_order(r), vals[0], vals[1]))
for t, a, b in tests:
    assert a != b and sum(v is not None for v in t) <= 10**4
    print(json.dumps({"root": t, "p": a, "q": b}))
