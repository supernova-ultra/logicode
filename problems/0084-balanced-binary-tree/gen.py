import json, random
from collections import deque

random.seed(84)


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


def avl_shape(n):
    """A balanced tree with n nodes: split the remaining nodes almost evenly."""
    if n == 0:
        return None
    node = N(val())
    left = (n - 1) // 2 + random.choice([0, 0, 1]) * ((n - 1) % 2)
    node.l, node.r = avl_shape(left), avl_shape(n - 1 - left)
    return node


def fib_tree(h):
    """The sparsest balanced tree of height h: still balanced, but heights differ by 1 everywhere."""
    if h <= 0:
        return None
    node = N(val())
    node.l, node.r = fib_tree(h - 1), fib_tree(h - 2)
    return node


tests = [[3, 9, 20, None, None, 15, 7], [1, 2, 2, 3, 3, None, None, 4, 4], [], [1], [1, 2], [1, None, 2],
         [1, 2, None, 3], [1, None, 2, None, 3], [1, 2, 2, 3, None, None, 3, 4, None, None, 4],
         [1, 2, 3, 4, 5, 6, None, 8]]
tests.append(level_order(avl_shape(NMAX)))
tests.append(level_order(fib_tree(18)))                 # 6764 nodes, balanced
t = fib_tree(17)
deep = t
while deep.l:
    deep = deep.l
deep.l = N(val())
deep.l.l = N(val())                                      # one extra pair at the bottom breaks it
tests.append(level_order(t))
for n in [10, 100, 1000, NMAX]:
    tests.append(level_order(random_shape(n, val)))
tests.append(level_order(chain(NMAX, val)))
tests.append(level_order(perfect(13, val)))
for t in tests:
    assert sum(x is not None for x in t) <= NMAX
    print(json.dumps({"root": t}))
