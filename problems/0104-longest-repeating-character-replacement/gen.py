import json, random, string

random.seed(104)
N = 10**5
U = string.ascii_uppercase


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


tests = [("ABAB", 2), ("AABABBA", 1), ("A", 0), ("A", 1), ("AB", 0), ("AB", 1), ("AAAA", 0), ("ABCDE", 1),
         ("ABCDE", 5), ("ABBB", 2), ("BAAAB", 2), ("ABAA", 0), ("AAAB", 0), ("ABCABCABC", 2),
         ("KRSCDCSONAJNHLBMDQGIFCPEKPOHQIHLTDIQGEKLRLCQNBOHNDQGHJPNDQPERNFSSSRDEQLFPCCCARFMDLHADJADAGNNSBNCJQOF", 4)]
for n in [10, 100, 1000]:
    for letters in ["AB", "ABC", U]:
        tests.append((rnd(n, letters), random.randint(0, n // 4)))
tests.append((rnd(N, "AB"), 0))
tests.append((rnd(N, "AB"), 500))
tests.append((rnd(N, U), 1000))
tests.append((rnd(N, U), N))
tests.append((rnd(N, U), 0))
tests.append(("A" * N, 0))
tests.append(("AB" * (N // 2), N // 4))
tests.append(("".join(U[i % 26] for i in range(N)), 37))
long_run = rnd(40000, "BCD") + "A" * 15000 + rnd(5000, "BC") + "A" * 15000 + rnd(25000, "BCD")
tests.append((long_run, 5000))                       # two A-runs joined by exactly k changes
tests.append((long_run, 4999))
for s, k in tests:
    assert 1 <= len(s) <= N and all(c in U for c in s) and 0 <= k <= len(s)
    print(json.dumps({"s": s, "k": k}))
