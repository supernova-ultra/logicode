import json, random, sys
from collections import deque

random.seed(12)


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
    """Random shape: each new node hangs under a random free slot."""
    if n == 0:
        return None
    root = N(random.randint(-100, 100))
    slots = [(root, 0), (root, 1)]
    for _ in range(n - 1):
        k = random.randrange(len(slots))
        parent, side = slots[k]
        slots[k] = slots[-1]
        slots.pop()
        c = N(random.randint(-100, 100))
        if side == 0:
            parent.l = c
        else:
            parent.r = c
        slots += [(c, 0), (c, 1)]
    return root


def chain(n, side):
    root = cur = N(0)
    for i in range(1, n):
        c = N(i % 201 - 100)
        if side == 0 or (side == 2 and i % 2):
            cur.l = c
        else:
            cur.r = c
        cur = c
    return root


def complete(n):
    return list(range(n))


trees = [[1], [1, 2], [1, 2, 3, 4, None, None, 5], [0, 0, 0, 0, 0, 0, 0]]
trees.append([v % 201 - 100 for v in complete(1023)])
for n in [10, 100, 1000, 10000]:
    trees.append(level_order(random_tree(n)))
for side in [0, 1, 2]:
    trees.append(level_order(chain(10000 if side < 2 else 5000, side)))
for t in trees:
    print(json.dumps({"root": t}))
