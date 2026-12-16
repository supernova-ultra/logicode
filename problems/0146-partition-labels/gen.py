import json, random, string

random.seed(146)
N = 10**5
L = string.ascii_lowercase


def blocks(sizes, alpha_per_block):
    """Consecutive blocks that use disjoint letter sets."""
    letters = list(L)
    random.shuffle(letters)
    out, k = [], 0
    for size in sizes:
        a = letters[k:k + alpha_per_block]
        k += alpha_per_block
        part = [random.choice(a) for _ in range(size)]
        part[0] = part[-1] = a[0]
        out.append("".join(part))
    return "".join(out)


tests = ["ababcbacadefegdehijhklij", "eccbbbbdec", "a", "ab", "aa", "aba", "abcdefghijklmnopqrstuvwxyz",
         "abcdefghijklmnopqrstuvwxyza", "caedbdedda", "qiejxqfnqceocmy", "vhaagbqkaq"]
for n in [10, 100, 1000, N]:
    tests.append("".join(random.choice(L) for _ in range(n)))
    tests.append("".join(random.choice(L[:5]) for _ in range(n)))
tests.append(blocks([3] * 26, 1))
tests.append(blocks([N // 13] * 13, 2))
tests.append(blocks([random.randint(1, 8000) for _ in range(8)], 3))
tests.append(L * (N // 26))
tests.append("".join(c * (N // 26) for c in L))                    # 26 equal parts
tests.append("a" * N)
tests.append("".join(sorted(random.choice(L) for _ in range(N))))
for s in tests:
    assert 1 <= len(s) <= N and all(c in L for c in s)
    print(json.dumps({"s": s}))
