import json, random
from collections import deque

random.seed(171)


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
val = lambda: random.randint(-V, V)
cnt = [0]


def seq():
    cnt[0] += 1
    return cnt[0] % 2001 - V


tests = [[3, 9, 20, None, None, 15, 7], [1], [], [1, 2], [1, None, 2], [1, 2, 3, 4, 5, 6, 7],
         [1, 2, 3, 4, None, None, 5], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
         [0, 2, 4, 1, None, 3, -1, 5, 1, None, 6, None, 8], [-1000, 1000, 0]]
for n in [5, 10, 100, 1000, 10**4]:
    tests.append(level_order(random_shape(n, val)))
    cnt[0] = 0
    tests.append(level_order(random_shape(n, seq)))
for side in "lr":
    tests.append(level_order(chain(10**4, val, side)))
tests.append(level_order(zigzag(10**4, val)))
cnt[0] = 0
tests.append(level_order(perfect(13, seq)))              # 8191 nodes, distinct-ish values in order
for t in tests:
    assert len([x for x in t if x is not None]) <= 10**4 and (not t or t[-1] is not None)
    assert all(x is None or -V <= x <= V for x in t)
    print(json.dumps({"root": t}))
