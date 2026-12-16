import json, random

random.seed(166)
f = lambda x: f"{x:04d}"


def neighbours(s):
    out = []
    for i in range(4):
        d = int(s[i])
        for nd in ((d + 1) % 10, (d + 9) % 10):
            out.append(s[:i] + str(nd) + s[i + 1:])
    return out


def wall_around(t):
    return neighbours(t)


tests = [(["0201", "0101", "0102", "1212", "2002"], "0202"), (["8888"], "0009"),
         (["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"], "8888"), (["0000"], "8888"),
         (["1234"], "0000"), (["5555"], "5555"[:3] + "4"), (["1000"], "5555"), (["9999"], "5555"),
         (wall_around("0000"), "1111"), (["0001", "0010", "0100", "1000", "0009", "0090", "0900"], "9000")]
for k in [1, 10, 100, 500, 500, 500]:
    dead = sorted({f(random.randrange(10000)) for _ in range(k)} - {"0000"})
    t = f(random.randrange(10000))
    while t in dead:
        t = f(random.randrange(10000))
    tests.append((dead, t))
# A ring of dead ends around the target at distance 2: unreachable only if the ring is complete.
t = "5555"
ring = sorted({n2 for n1 in neighbours(t) for n2 in neighbours(n1)} - {t} - set(neighbours(t)))
tests.append((ring[:500], t))
tests.append((ring[:-1], t))
# Only one way out of the start: the short way 0000 → 1000 → 1001 is blocked.
tests.append((sorted(n for n in neighbours("0000") if n != "0009"), "1001"))
# About half of the 1xxx states are blocked: BFS has to find a path through the gaps.
gate = {"1234", "1999"}
dead = sorted(f(x) for x in range(1000, 2000) if f(x) not in gate and random.random() < 0.45)[:500]
tests.append((dead, "2000"))
for dead, t in tests:
    assert 1 <= len(dead) <= 500 and all(len(d) == 4 and d.isdigit() for d in dead) and t not in dead
    assert len(t) == 4 and t.isdigit()
    print(json.dumps({"deadends": dead, "target": t}))
