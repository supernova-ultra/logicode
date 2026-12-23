import json, random

random.seed(233)
tests = ["/uy/rasmlar/../musiqa/", "/../a//b/./c", "/a/.../b/..", "/", "/..", "/.", "//", "/a/..", "/a/../..", "/..a/b..", "/a//b////c/d//././/..",
         "/a/b/c/../../..", "/../../../x", "/....", "/a_b/.c", "/a/./b/../../c/"]
P = [".", "..", "..", "", "a", "bb", "...", "x1", "..z"]
for _ in range(14):
    tests.append("/" + "/".join(random.choice(P) for _ in range(random.randint(1, 9))))
tests += ["/" + "/".join(random.choice(P) for _ in range(850)), "/a" * 1500, ("/a" * 600) + ("/.." * 599), "/" * 3000, "/" + "k" * 2999]
for p in dict.fromkeys(tests):
    print(json.dumps({"path": p[:3000]}))
