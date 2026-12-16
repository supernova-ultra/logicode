import json, random, copy
from collections import deque

random.seed(49)
V = 10**4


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


def random_tree(n):
    if n == 0:
        return None
    root = N(random.randint(-V, V))
    slots = [(root, 0), (root, 1)]
    for _ in range(n - 1):
        k = random.randrange(len(slots))
        parent, side = slots[k]
        slots[k] = slots[-1]
        slots.pop()
        c = N(random.randint(-V, V))
        if side == 0:
            parent.l = c
        else:
            parent.r = c
        slots += [(c, 0), (c, 1)]
    return root


def nodes(root):
    out, st = [], [root]
    while st:
        n = st.pop()
        if n:
            out.append(n)
            st += [n.l, n.r]
    return out


def chain(n):
    root = cur = N(0)
    for i in range(1, n):
        cur.r = N(i % 100)
        cur = cur.r
    return root


tests = [([], []), ([1], []), ([], [1]), ([1], [1]), ([1], [2]), ([1, 2, 3], [1, 2, 3]), ([1, 2], [1, None, 2]),
         ([1, 2, 1], [1, 1, 2]), ([0, 0], [0, None, 0]), ([V, -V], [V, -V])]
for n in [10, 100, 1000, 10**4]:
    t = random_tree(n)
    tests.append((level_order(t), level_order(t)))
    u = copy.deepcopy(t)
    x = random.choice(nodes(u))
    x.v = x.v + 1 if x.v < V else x.v - 1                   # one value differs
    tests.append((level_order(t), level_order(u)))
    u = copy.deepcopy(t)
    leaf = random.choice([x for x in nodes(u) if x.l is None or x.r is None])
    if leaf.l is None:
        leaf.l = N(5)
    else:
        leaf.r = N(5)
    tests.append((level_order(t), level_order(u)))           # one extra node
c = chain(10**4)
tests.append((level_order(c), level_order(c)))
for p, q in tests:
    print(json.dumps({"p": p, "q": q}))
