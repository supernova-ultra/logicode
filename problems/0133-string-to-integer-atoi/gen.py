import json, random, string

random.seed(133)
ALPHA = string.ascii_letters + string.digits + " +-."
tests = ["42", "   -042", "1337c0d3", "0-1", "words and 987", "", " ", "-", "+", "+-12", "-+12", "  +0 123",
         "-91283472332", "91283472332", "2147483647", "2147483648", "-2147483648", "-2147483649", "00000000000012345678",
         "-0000000000000", "3.14159", ".1", "  -  1", "   +1a", "21474836460", "-21474836480", "9" * 200,
         "-" + "0" * 190 + "123", "+" + "0" * 199, "  " + "7" * 10, "1 2", "-5-", "abc-12", "   0000002147483647",
         "  -2147483647", "2147483646", "1095502006p8"]
while len(tests) < 70:
    kind = random.randrange(4)
    if kind == 0:
        tests.append(" " * random.randint(0, 5) + random.choice(["", "+", "-"]) + "".join(random.choice(string.digits) for _ in range(random.randint(1, 15))) + "".join(random.choice(ALPHA) for _ in range(random.randint(0, 5))))
    elif kind == 1:
        tests.append("".join(random.choice(ALPHA) for _ in range(random.randint(1, 30))))
    elif kind == 2:
        tests.append(random.choice(["", "-", "+"]) + str(random.randint(0, 2**33)))
    else:
        tests.append(" " * random.randint(0, 10) + random.choice(["-", "+"]) + "0" * random.randint(0, 20) + str(random.randint(0, 10**12)))
for s in tests:
    assert len(s) <= 200 and all(c in ALPHA for c in s)
    print(json.dumps({"s": s}))
