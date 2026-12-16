import json, random, string

random.seed(93)


def mutate(w, alpha):
    i = random.randrange(len(w))
    return w[:i] + random.choice([c for c in alpha if c != w[i]]) + w[i + 1:]


def dense(L, alpha, count):
    """Many words over a small alphabet: lots of one-letter neighbours."""
    words = set()
    while len(words) < count:
        words.add("".join(random.choice(alpha) for _ in range(L)))
    return sorted(words)


def walk_dict(L, steps, extra, alpha):
    """A long chain of one-letter changes plus random noise words."""
    w = "".join(random.choice(alpha) for _ in range(L))
    begin, chain = w, []
    seen = {w}
    while len(chain) < steps:
        nxt = mutate(w, alpha)
        if nxt not in seen:
            seen.add(nxt)
            chain.append(nxt)
            w = nxt
    words = set(chain)
    while len(words) < steps + extra:
        words.add("".join(random.choice(alpha) for _ in range(L)))
    words.discard(begin)
    return begin, chain[-1], sorted(words)


EX = ["hot", "dot", "dog", "lot", "log", "cog"]
tests = [("hit", "cog", EX), ("hit", "cog", EX[:-1]), ("a", "c", ["a", "b", "c"]), ("hot", "dog", ["hot", "dog"]),
         ("hot", "dot", ["hot", "dot"]), ("ab", "cd", ["ad", "cd"]), ("ab", "cd", ["cb", "cd", "ad"]),
         ("leet", "code", ["lest", "leet", "lose", "code", "lode", "robe", "lost"]), ("a", "b", ["b"])]
for L, alpha, count in [(3, "abcde", 100), (4, "abc", 81), (5, "abcd", 1000), (6, "abc", 729), (8, "ab", 256)]:
    d = dense(L, alpha, count)
    begin = "".join(random.choice(alpha) for _ in range(L))
    while begin == d[-1]:
        begin = "".join(random.choice(alpha) for _ in range(L))
    tests.append((begin, d[-1], d))
for L, steps, extra in [(5, 200, 4000), (10, 1000, 4000), (7, 3000, 2000)]:
    tests.append(walk_dict(L, steps, extra, string.ascii_lowercase))
b, e, d = walk_dict(10, 500, 4500, string.ascii_lowercase)
tests.append((b, e, [w for w in d if w != e]))                    # endWord missing: 0
d = dense(5, string.ascii_lowercase[:6], 5000)
tests.append(("zzzzz", d[0], d))                                  # beginWord shares no letter with the alphabet
# Half of the dictionary is a dense connected block, the other half (with endWord) shares no letter with it,
# so it is never reached. BFS visits the whole block, and comparing each visited word with every unvisited
# one (O(N²·L)) is too slow.
for L, near, far, size in [(8, "abc", "xyz", 5000), (10, "ab", "wxyz", 1024)]:
    block = dense(L, near, size)
    noise = dense(L, far, 10**4 - size)
    if "z" * L not in noise:
        noise[-1] = "z" * L
    tests.append(("a" * L, "z" * L, block + noise))
for begin, end, words in tests:
    assert begin != end and len(words) <= 10**4 and len(set(words)) == len(words)
    assert all(len(w) == len(begin) for w in words + [end])
    print(json.dumps({"beginWord": begin, "endWord": end, "wordList": words}))
