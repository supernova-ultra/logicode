import json, random
from collections import deque

random.seed(60)
V = 1000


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


tests = [[], [1], [3, 9, 20, None, None, 15, 7], [1, 2], [1, None, 2], [1, 2, 3, 4, 5, 6, 7], [1, 2, None, 3, None, 4],
         [-1000, 1000, 0]]
for n in [10, 100, 1000, 10**4]:
    tests.append(level_order(random_tree(n)))
c = chain(10**4)
tests.append(level_order(c))
tests.append([v % 2001 - 1000 for v in range(8191)])          # a perfect tree of 13 levels
for t in tests:
    print(json.dumps({"root": t}))
