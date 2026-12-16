import json, random
from collections import deque

random.seed(82)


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


V = 3 * 10**4
NMAX = 10**4


def distinct_values(n):
    pool = iter(random.sample(range(-V, V + 1), n))
    return lambda: next(pool)


def traversals(root):
    pre, ino = [], []
    st = [root]
    while st:
        n = st.pop()
        if n:
            pre.append(n.v)
            st += [n.r, n.l]
    st, cur = [], root
    while st or cur:
        while cur:
            st.append(cur)
            cur = cur.l
        cur = st.pop()
        ino.append(cur.v)
        cur = cur.r
    return pre, ino


trees = []
for n in [1, 2, 2, 3, 5, 10, 100, 1000, NMAX]:
    trees.append(random_shape(n, distinct_values(n)))
trees.append(chain(NMAX, distinct_values(NMAX), "l"))
trees.append(chain(NMAX, distinct_values(NMAX), "r"))
trees.append(zigzag(NMAX, distinct_values(NMAX)))
trees.append(perfect(13, distinct_values(2**13 - 1)))
tests = [([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]), ([-1], [-1]), ([1, 2], [2, 1]), ([1, 2], [1, 2]),
         ([1, 2, 3], [3, 2, 1]), ([1, 2, 3], [1, 2, 3])]
tests += [traversals(t) for t in trees]
for pre, ino in tests:
    assert sorted(pre) == sorted(ino) and len(set(pre)) == len(pre) <= NMAX
    print(json.dumps({"preorder": pre, "inorder": ino}))
