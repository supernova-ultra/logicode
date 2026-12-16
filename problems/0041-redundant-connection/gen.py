import json, random

random.seed(41)
N = 10**5


def norm(a, b):
    return [min(a, b), max(a, b)]


def case(n, cycle_first=False, shape="random"):
    """A tree on 1..n plus one extra edge; returns the shuffled edge list."""
    labels = list(range(1, n + 1))
    random.shuffle(labels)
    tree = []
    for i in range(1, n):
        p = i - 1 if shape == "path" else random.randrange(i)
        tree.append(norm(labels[i], labels[p]))
    existing = set(map(tuple, tree))
    while True:
        a, b = random.sample(range(1, n + 1), 2)
        e = norm(a, b)
        if tuple(e) not in existing:
            break
    edges = tree + [e]
    random.shuffle(edges)
    if cycle_first:
        # Put the cycle's edges first, so the answer sits early in the list.
        adj = {}
        for x, y in tree:
            adj.setdefault(x, []).append(y)
            adj.setdefault(y, []).append(x)
        prev, stack = {e[0]: None}, [e[0]]
        while stack:
            x = stack.pop()
            for y in adj.get(x, []):
                if y not in prev:
                    prev[y] = x
                    stack.append(y)
        path, x = set(), e[1]
        while prev[x] is not None:
            path.add(tuple(norm(x, prev[x])))
            x = prev[x]
        path.add(tuple(e))
        edges.sort(key=lambda ed: tuple(ed) not in path)
    return edges


tests = [[[1, 2], [1, 3], [2, 3]], [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [[1, 3], [2, 3], [1, 2]],
         [[2, 3], [1, 2], [1, 3]], [[1, 2], [1, 3], [1, 4], [3, 4]], [[3, 4], [1, 2], [2, 4], [3, 5], [2, 5]]]
for n in [10, 100, 1000]:
    tests.append(case(n))
tests.append(case(N))
tests.append(case(N, cycle_first=True))
tests.append(case(N, shape="path"))
tests.append(case(N, cycle_first=True, shape="path"))
path = [[i, i + 1] for i in range(1, N)] + [[1, N]]
tests.append(path)                                        # one huge cycle closed last
tests.append([[1, N]] + [[i, i + 1] for i in range(1, N)])  # ... closed by [N-1, N]
for t in tests:
    print(json.dumps({"edges": t}))
