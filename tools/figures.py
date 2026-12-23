"""Exact diagrams for problem statements, drawn with Pillow.

    python3 tools/figures.py            # draws every figure
    python3 tools/figures.py container  # only the named ones

Each figure is written twice into problems/<dir>/img/: <name>.webp for the light
theme and <name>.dark.webp for the dark one, in the app's own colours. The
numbers come from the problems' examples, so they must stay in sync with
problem.yaml. Pictures carry no words, only numbers and symbols, so one file
serves both languages.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent / "problems"
S = 2  # drawn at 2x for sharp lines on high-density screens

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

THEMES = {
    "light": dict(bg=(255, 255, 255), text=(28, 28, 30), text2=(110, 110, 118), line=(199, 199, 204),
                  bar=(209, 209, 214), accent=(88, 86, 214), accent_soft=(222, 221, 248),
                  water=(90, 170, 255), water_soft=(210, 232, 255), orange=(255, 159, 10),
                  rotten=(120, 110, 60), empty=(242, 242, 247), success=(40, 167, 69),
                  danger=(255, 59, 48), danger_soft=(255, 226, 224),
                  islands=[(90, 170, 255), (52, 199, 89), (255, 159, 10), (255, 69, 58)]),
    "dark": dict(bg=(28, 28, 30), text=(255, 255, 255), text2=(160, 160, 170), line=(72, 72, 74),
                 bar=(72, 72, 78), accent=(125, 122, 255), accent_soft=(52, 50, 96),
                 water=(64, 156, 255), water_soft=(28, 60, 100), orange=(255, 159, 10),
                 rotten=(130, 120, 70), empty=(44, 44, 46), success=(48, 209, 88),
                 danger=(255, 69, 58), danger_soft=(92, 38, 36),
                 islands=[(64, 156, 255), (48, 209, 88), (255, 159, 10), (255, 69, 58)]),
}


def font(size, path=FONT):
    return ImageFont.truetype(path, size * S)


class Canvas:
    def __init__(self, w, h, theme):
        self.t = THEMES[theme]
        self.img = Image.new("RGB", (w * S, h * S), self.t["bg"])
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=radius * S, fill=fill,
                                 outline=outline, width=width * S)

    def line(self, pts, color, width=2):
        self.d.line([(x * S, y * S) for x, y in pts], fill=color, width=width * S, joint="curve")

    def text(self, x, y, s, size=14, color=None, anchor="mm", path=FONT):
        self.d.text((x * S, y * S), s, font=font(size, path), fill=color or self.t["text"], anchor=anchor)

    def circle(self, x, y, r, fill=None, outline=None, width=2):
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill, outline=outline, width=width * S)

    def arrow(self, x0, y0, x1, y1, color, width=2, head=8):
        self.line([(x0, y0), (x1, y1)], color, width)
        a = math.atan2(y1 - y0, x1 - x0)
        p1 = (x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45))
        p2 = (x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45))
        self.d.polygon([(x1 * S, y1 * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=color)

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.img.save(path, "WEBP", lossless=True, method=6)


# ----------------------------------------------------------------- shapes

def bars(c, heights, x0, y_base, unit, bw, gap, colors=None, labels=True):
    """Bars standing on y_base; returns the x of each bar's left edge."""
    xs = []
    for i, h in enumerate(heights):
        x = x0 + i * (bw + gap)
        xs.append(x)
        col = (colors or {}).get(i, c.t["bar"])
        if h > 0:
            c.rect(x, y_base - h * unit, x + bw, y_base, fill=col, radius=3)
        if labels:
            c.text(x + bw / 2, y_base + 16, str(i), 11, c.t["text2"], path=MONO)
    c.line([(x0 - 10, y_base), (x0 + len(heights) * (bw + gap) - gap + 10, y_base)], c.t["line"], 2)
    return xs


def grid(c, values, x0, y0, cell, fills=None, text_color=None, size=16):
    for i, row in enumerate(values):
        for j, v in enumerate(row):
            x, y = x0 + j * cell, y0 + i * cell
            fill = (fills or {}).get((i, j), c.t["empty"])
            c.rect(x + 2, y + 2, x + cell - 2, y + cell - 2, fill=fill, radius=6)
            if v is not None and v != "":
                c.text(x + cell / 2, y + cell / 2, str(v), size, text_color or c.t["text"], path=MONO_BOLD)


# ---------------------------------------------------------------- figures

def fig_container(theme):
    h = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    c = Canvas(600, 330, theme)
    unit, bw, gap, x0, base = 30, 34, 26, 50, 285
    xs = bars(c, h, x0, base, unit, bw, gap, colors={1: c.t["accent"], 8: c.t["accent"]})
    left, right, level = xs[1] + bw, xs[8], 7
    c.rect(left, base - level * unit, right, base, fill=c.t["water"] + (90,))
    c.line([(left, base - level * unit), (right, base - level * unit)], c.t["water"], 2)
    for i, x in enumerate(xs):
        c.text(x + bw / 2, base - h[i] * unit - 12, str(h[i]), 12, c.t["text2"], path=MONO)
    c.text((left + right) / 2, base - level * unit / 2, "7 × 7 = 49", 18, c.t["text"], path=MONO_BOLD)
    return c


def fig_trap(theme):
    h = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    n = len(h)
    lm = [max(h[: i + 1]) for i in range(n)]
    rm = [max(h[i:]) for i in range(n)]
    c = Canvas(600, 250, theme)
    unit, bw, gap, x0, base = 52, 40, 6, 22, 205
    for i in range(n):
        w = min(lm[i], rm[i]) - h[i]
        if w > 0:
            x = x0 + i * (bw + gap)
            c.rect(x - gap / 2, base - (h[i] + w) * unit, x + bw + gap / 2, base - h[i] * unit, fill=c.t["water_soft"])
    bars(c, h, x0, base, unit, bw, gap, colors={i: c.t["text2"] for i in range(n)})
    return c


def fig_histogram(theme):
    h = [2, 1, 5, 6, 2, 3]
    c = Canvas(600, 330, theme)
    unit, bw, gap, x0, base = 40, 70, 12, 60, 290
    xs = bars(c, h, x0, base, unit, bw, gap)
    x_l, x_r = xs[2], xs[3] + bw
    c.rect(x_l, base - 5 * unit, x_r, base, fill=c.t["accent"], radius=3)
    for i, x in enumerate(xs):
        c.text(x + bw / 2, base - h[i] * unit - 12, str(h[i]), 13, c.t["text2"], path=MONO)
    c.text((x_l + x_r) / 2, base - 2.5 * unit, "5 × 2 = 10", 17, (255, 255, 255), path=MONO_BOLD)
    return c


def fig_rotate(theme):
    a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    r = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    c = Canvas(600, 260, theme)
    cell = 64
    first = {(0, j): c.t["accent_soft"] for j in range(3)}
    last_col = {(i, 2): c.t["accent_soft"] for i in range(3)}
    grid(c, a, 60, 34, cell, fills=first, size=20)
    grid(c, r, 348, 34, cell, fills=last_col, size=20)
    c.arrow(270, 130, 330, 130, c.t["accent"], 3, 12)
    c.text(300, 108, "90°", 15, c.t["accent"], path=MONO_BOLD)
    return c


def fig_spiral(theme):
    m = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    order = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (2, 0), (1, 0), (1, 1), (1, 2)]
    c = Canvas(600, 300, theme)
    cell, x0, y0 = 80, 140, 30
    grid(c, m, x0, y0, cell, size=20)
    pts = [(x0 + j * cell + cell / 2, y0 + i * cell + cell / 2) for i, j in order]
    for k in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[k], pts[k + 1]
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        sx, sy = xa + dx / L * 17, ya + dy / L * 17
        ex, ey = xb - dx / L * 17, yb - dy / L * 17
        c.arrow(sx, sy, ex, ey, c.t["accent"], 3, 10)
    return c


def house(c, x, y, w, h, fill, outline):
    roof = [(x - 6, y), (x + w / 2, y - h * 0.45), (x + w + 6, y)]
    c.d.polygon([(px * S, py * S) for px, py in roof], fill=outline)
    c.rect(x, y, x + w, y + h, fill=fill, outline=outline, width=2, radius=4)
    c.rect(x + w / 2 - 11, y + h - 32, x + w / 2 + 11, y + h, fill=outline, radius=3)


def fig_houses(theme):
    v = [2, 7, 9, 3, 1]
    chosen = {0, 2, 4}
    c = Canvas(600, 250, theme)
    w, gap, x0, y = 82, 28, 32, 92
    for i, val in enumerate(v):
        x = x0 + i * (w + gap)
        on = i in chosen
        house(c, x, y, w, 88, c.t["accent_soft"] if on else c.t["empty"], c.t["accent"] if on else c.t["bar"])
        c.text(x + w / 2, y + 30, str(val), 22, c.t["accent"] if on else c.t["text2"], path=MONO_BOLD)
        c.text(x + w / 2, y + 112, str(i + 1), 12, c.t["text2"], path=MONO)
    c.text(300, 228, "2 + 9 + 1 = 12", 17, c.t["text"], path=MONO_BOLD)
    return c


def fig_minutes(theme):
    g = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
    frames = [g]
    while True:
        cur = [row[:] for row in frames[-1]]
        changed = False
        for i in range(3):
            for j in range(3):
                if frames[-1][i][j] == 1 and any(
                        0 <= x < 3 and 0 <= y < 3 and frames[-1][x][y] == 2
                        for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))):
                    cur[i][j] = 2
                    changed = True
        if not changed:
            break
        frames.append(cur)
    assert len(frames) == 5, len(frames)
    c = Canvas(600, 170, theme)
    cell, step = 30, 116
    for k, f in enumerate(frames):
        x0 = 30 + k * step
        fills = {}
        for i in range(3):
            for j in range(3):
                fills[(i, j)] = {0: c.t["empty"], 1: c.t["orange"], 2: c.t["rotten"]}[f[i][j]]
        grid(c, [[""] * 3] * 3, x0, 42, cell, fills=fills)
        c.text(x0 + 45, 22, f"t = {k}", 13, c.t["text2"], path=MONO)
        if k < 4:
            c.arrow(x0 + 96, 87, x0 + 110, 87, c.t["line"], 2, 6)
    return c


def tree(c, values, cx, y0, spread, level_gap, r=18, fill=None, marks=None):
    """Draws a complete-ish tree given in level order (None for gaps).

    marks maps a level-order index to (fill, outline) for highlighted nodes.
    Returns the centre of every node by index.
    """
    pos = {}
    for idx, v in enumerate(values):
        if v is None:
            continue
        depth = int(math.log2(idx + 1))
        first = 2 ** depth - 1
        k = idx - first
        width = spread * 2
        x = cx - spread + (k + 0.5) * width / (2 ** depth)
        y = y0 + depth * level_gap
        pos[idx] = (x, y)
    for idx, (x, y) in pos.items():
        if idx > 0:
            px, py = pos[(idx - 1) // 2]
            c.line([(px, py), (x, y)], c.t["line"], 2)
    for idx, (x, y) in pos.items():
        f, o = (marks or {}).get(idx, (fill or c.t["accent_soft"], c.t["accent"]))
        c.circle(x, y, r, fill=f, outline=o, width=2)
        c.text(x, y, str(values[idx]), 15, c.t["text"], path=MONO_BOLD)
    return pos


def fig_invert(theme):
    c = Canvas(600, 220, theme)
    tree(c, [4, 2, 7, 1, 3, 6, 9], 150, 40, 120, 70)
    tree(c, [4, 7, 2, 9, 6, 3, 1], 450, 40, 120, 70)
    c.arrow(280, 110, 320, 110, c.t["accent"], 3, 10)
    return c


def chain(c, values, x0, y, color, end="∅"):
    w, gap = 58, 34
    for i, v in enumerate(values):
        x = x0 + i * (w + gap)
        c.rect(x, y - 22, x + w, y + 22, fill=c.t["accent_soft"], outline=color, width=2, radius=8)
        c.text(x + w / 2, y, str(v), 17, c.t["text"], path=MONO_BOLD)
        c.arrow(x + w + 4, y, x + w + gap - 4, y, c.t["text2"], 2, 8)
    xe = x0 + len(values) * (w + gap)
    c.text(xe + 10, y, end, 18, c.t["text2"], path=FONT)


def fig_reverse(theme):
    c = Canvas(600, 170, theme)
    chain(c, [1, 2, 3, 4, 5], 60, 45, c.t["line"])
    c.arrow(300, 72, 300, 100, c.t["accent"], 3, 10)
    chain(c, [5, 4, 3, 2, 1], 60, 128, c.t["accent"])
    return c


def fig_intervals(theme):
    before = [(1, 3), (2, 6), (8, 10), (15, 18)]
    after = [(1, 6), (8, 10), (15, 18)]
    c = Canvas(600, 250, theme)
    x0, unit = 40, 28

    def X(v):
        return x0 + v * unit

    rows = [42, 92, 42, 42]
    for (s, e), y in zip(before, rows):
        c.rect(X(s), y - 9, X(e), y + 9, fill=c.t["bar"], radius=9)
        c.text(X(s), y + 21, str(s), 11, c.t["text2"], path=MONO)
        c.text(X(e), y + 21, str(e), 11, c.t["text2"], path=MONO)
    c.arrow(300, 124, 300, 146, c.t["accent"], 3, 9)
    for s, e in after:
        c.rect(X(s), 166, X(e), 184, fill=c.t["accent"], radius=9)
        c.text(X(s), 198, str(s), 11, c.t["text2"], path=MONO)
        c.text(X(e), 198, str(e), 11, c.t["text2"], path=MONO)
    c.line([(X(0), 225), (X(19), 225)], c.t["line"], 2)
    for v in range(0, 20):
        c.line([(X(v), 221), (X(v), 229)], c.t["line"], 2 if v % 5 == 0 else 1)
    return c


def fig_islands(theme):
    g = [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]
    m, n = len(g), len(g[0])
    label, k = {}, 0
    for i in range(m):
        for j in range(n):
            if g[i][j] == 1 and (i, j) not in label:
                stack = [(i, j)]
                label[(i, j)] = k
                while stack:
                    x, y = stack.pop()
                    for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= a < m and 0 <= b < n and g[a][b] == 1 and (a, b) not in label:
                            label[(a, b)] = k
                            stack.append((a, b))
                k += 1
    assert k == 3
    c = Canvas(600, 300, theme)
    cell = 62
    fills = {pos: c.t["islands"][lab] for pos, lab in label.items()}
    for i in range(m):
        for j in range(n):
            fills.setdefault((i, j), c.t["water_soft"])
    grid(c, [["1" if v else "0" for v in row] for row in g], (600 - n * cell) / 2, 26, cell, fills=fills, size=18)
    return c


def edge(c, a, b, r, color, width=2, directed=True, label=None, label_side=1, head=9):
    """A line between two circles of radius r; an arrow head when directed."""
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    sx, sy, ex, ey = x0 + ux * r, y0 + uy * r, x1 - ux * (r + 2), y1 - uy * (r + 2)
    if directed:
        c.arrow(sx, sy, ex, ey, color, width, head)
    else:
        c.line([(sx, sy), (ex, ey)], color, width)
    if label is not None:
        mx, my = (sx + ex) / 2 - uy * 14 * label_side, (sy + ey) / 2 + ux * 14 * label_side
        c.circle(mx, my, 11, fill=c.t["bg"])
        c.text(mx, my, str(label), 13, color, path=MONO_BOLD)


def node(c, x, y, label, r=20, fill=None, outline=None, text=None):
    c.circle(x, y, r, fill=fill or c.t["accent_soft"], outline=outline or c.t["accent"], width=2)
    c.text(x, y, str(label), 15, text or c.t["text"], path=MONO_BOLD)


def verdict(c, x, y, ok):
    c.text(x, y, "✓" if ok else "✗", 26, c.t["success"] if ok else c.t["danger"], path=FONT_BOLD)


def fig_subarray(theme):
    v = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    c = Canvas(600, 300, theme)
    unit, bw, gap, zero = 22, 44, 14, 150
    x0 = (600 - (len(v) * (bw + gap) - gap)) / 2
    lo, hi = 3, 6
    c.rect(x0 + lo * (bw + gap) - 7, 26, x0 + hi * (bw + gap) + bw + 7, 274, fill=c.t["accent_soft"], radius=10)
    for i, h in enumerate(v):
        x = x0 + i * (bw + gap)
        col = c.t["accent"] if lo <= i <= hi else c.t["bar"]
        top, bot = (zero - h * unit, zero) if h > 0 else (zero, zero - h * unit)
        c.rect(x, top, x + bw, bot, fill=col, radius=3)
        ty = top - 12 if h > 0 else bot + 12
        c.text(x + bw / 2, ty, str(h), 13, c.t["text"] if lo <= i <= hi else c.t["text2"], path=MONO_BOLD)
    c.line([(x0 - 10, zero), (600 - x0 + 10, zero)], c.t["line"], 2)
    c.text((x0 + lo * (bw + gap) + x0 + hi * (bw + gap) + bw) / 2, 262, "4 − 1 + 2 + 1 = 6", 15, c.t["accent"], path=MONO_BOLD)
    return c


def fig_prefix(theme):
    nums = [1, 2, 3, 4]
    left = [1, 1, 2, 6]
    right = [24, 12, 4, 1]
    ans = [24, 12, 8, 6]
    c = Canvas(600, 300, theme)
    cell, x0 = 70, 190
    rows = [(30, nums, c.t["empty"], c.t["text"]), (100, left, c.t["accent_soft"], c.t["text"]),
            (170, right, c.t["water_soft"], c.t["text"]), (240, ans, c.t["accent"], (255, 255, 255))]
    for y, vals, fill, col in rows:
        for j, val in enumerate(vals):
            x = x0 + j * cell
            c.rect(x + 3, y, x + cell - 3, y + 44, fill=fill, radius=8)
            c.text(x + cell / 2, y + 22, str(val), 17, col, path=MONO_BOLD)
    # Row markers: the left product grows to the right, the right product grows to the left.
    c.arrow(70, 122, 150, 122, c.t["accent"], 3, 10)
    c.arrow(150, 192, 70, 192, c.t["water"], 3, 10)
    c.text(110, 262, "=", 22, c.t["text2"], path=MONO_BOLD)
    for j in range(4):
        c.text(x0 + j * cell + cell / 2, 157, "×", 15, c.t["text2"], path=MONO_BOLD)
    return c


def fig_decisions(theme):
    c = Canvas(600, 300, theme)
    levels = [[()], [(1,), ()], [(1, 2), (1,), (2,), ()],
              [(1, 2, 3), (1, 2), (1, 3), (1,), (2, 3), (2,), (3,), ()]]
    ys = [34, 110, 186, 262]
    pos = {}
    for d, row in enumerate(levels):
        w = 600 / len(row)
        for k, sub in enumerate(row):
            pos[(d, k)] = (w * (k + 0.5), ys[d])
    for d in range(3):
        for k in range(len(levels[d])):
            (px, py) = pos[(d, k)]
            for side in (0, 1):
                cx, cy = pos[(d + 1, 2 * k + side)]
                take = side == 0
                col = c.t["accent"] if take else c.t["line"]
                c.line([(px, py + 14), (cx, cy - 14)], col, 3 if take else 2)
                if take:
                    c.text((px + cx) / 2 - 14, (py + cy) / 2, f"+{d + 1}", 12, c.t["accent"], path=MONO_BOLD)
    for (d, k), (x, y) in pos.items():
        sub = levels[d][k]
        label = ",".join(map(str, sub)) if sub else "∅"
        leaf = d == 3
        w = max(34, 11 * len(label) + 16)
        c.rect(x - w / 2, y - 14, x + w / 2, y + 14, fill=c.t["accent"] if leaf else c.t["accent_soft"],
               outline=c.t["accent"], width=2, radius=8)
        c.text(x, y, label, 13, (255, 255, 255) if leaf else c.t["text"], path=MONO_BOLD)
    return c


def fig_bst(theme):
    c = Canvas(600, 270, theme)
    tree(c, [5, 3, 7, 2, 4, 6, 8], 150, 40, 120, 70)
    bad = {0: (c.t["accent_soft"], c.t["accent"]), 5: (c.t["danger_soft"], c.t["danger"]),
           2: (c.t["accent_soft"], c.t["accent"])}
    pos = tree(c, [5, 4, 6, None, None, 3, 7], 450, 40, 120, 70, marks=bad)
    x, y = pos[5]
    c.text(x, y + 32, "(5, 6)", 12, c.t["danger"], path=MONO_BOLD)
    verdict(c, 150, 245, True)
    verdict(c, 450, 245, False)
    c.line([(300, 30), (300, 240)], c.t["line"], 1)
    return c


def fig_subarrays(theme):
    nums = [3, 4, 7, 2, -3, 1, 4, 2]
    spans = [(0, 1, 0), (2, 2, 0), (2, 5, 1), (5, 7, 2)]
    c = Canvas(600, 260, theme)
    cell = 62
    x0 = (600 - len(nums) * cell) / 2
    for j, v in enumerate(nums):
        x = x0 + j * cell
        c.rect(x + 3, 24, x + cell - 3, 72, fill=c.t["empty"], radius=8)
        c.text(x + cell / 2, 48, str(v), 18, c.t["text"], path=MONO_BOLD)
        c.text(x + cell / 2, 86, str(j), 11, c.t["text2"], path=MONO)
    for a, b, row in spans:
        y = 110 + row * 46
        c.rect(x0 + a * cell + 5, y, x0 + (b + 1) * cell - 5, y + 32, fill=c.t["accent_soft"],
               outline=c.t["accent"], width=2, radius=16)
        c.text((x0 + a * cell + x0 + (b + 1) * cell) / 2, y + 16, "Σ=7", 14, c.t["accent"], path=MONO_BOLD)
    return c


def fig_courses(theme):
    c = Canvas(600, 260, theme)
    r = 20
    left = {0: (70, 120), 1: (160, 60), 2: (160, 180), 3: (250, 120)}
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 3)]:
        edge(c, left[a], left[b], r, c.t["text2"])
    for k, (x, y) in left.items():
        node(c, x, y, k)
    right = {0: (350, 120), 1: (440, 120), 2: (530, 60), 3: (530, 180)}
    edge(c, right[0], right[1], r, c.t["text2"])
    for a, b in [(1, 2), (2, 3), (3, 1)]:
        edge(c, right[a], right[b], r, c.t["danger"], 3)
    for k, (x, y) in right.items():
        on = k in (1, 2, 3)
        node(c, x, y, k, fill=c.t["danger_soft"] if on else None, outline=c.t["danger"] if on else None)
    verdict(c, 160, 235, True)
    verdict(c, 455, 235, False)
    c.line([(300, 30), (300, 220)], c.t["line"], 1)
    return c


def fig_redundant(theme):
    c = Canvas(600, 260, theme)
    r = 22
    p = {1: (220, 60), 2: (380, 60), 3: (380, 200), 4: (220, 200), 5: (90, 60)}
    for a, b in [(1, 2), (2, 3), (3, 4)]:
        edge(c, p[a], p[b], r, c.t["accent"], 3, directed=False)
    edge(c, p[1], p[5], r, c.t["text2"], 2, directed=False)
    x0, y0 = p[1]
    x1, y1 = p[4]
    for k in range(0, 9, 2):  # a dashed line for the edge to remove
        t0, t1 = k / 9, (k + 1) / 9
        c.line([(x0, y0 + r + (y1 - y0 - 2 * r) * t0), (x0, y0 + r + (y1 - y0 - 2 * r) * t1)], c.t["danger"], 4)
    c.text(x0 - 46, (y0 + y1) / 2, "[1, 4]", 14, c.t["danger"], path=MONO_BOLD)
    for k, (x, y) in p.items():
        node(c, x, y, k, r=r)
    return c


def fig_delay(theme):
    c = Canvas(600, 280, theme)
    r = 22
    p = {1: (90, 140), 2: (300, 50), 3: (300, 230), 4: (510, 140)}
    best = {(1, 3), (3, 2), (2, 4)}
    for a, b, w in [(1, 2, 4), (1, 3, 1), (3, 2, 2), (2, 4, 1), (3, 4, 6)]:
        on = (a, b) in best
        side = -1 if (a, b) == (3, 2) else 1
        edge(c, p[a], p[b], r, c.t["accent"] if on else c.t["line"], 3 if on else 2, label=w, label_side=side)
    dist = {1: 0, 2: 3, 3: 1, 4: 4}
    for k, (x, y) in p.items():
        src = k == 1
        node(c, x, y, k, r=r, fill=c.t["accent"] if src else None, text=(255, 255, 255) if src else None)
        dx = 0 if k in (1, 4) else 44
        dy = 40 if k in (1, 4) else 0
        c.rect(x + dx - 18, y + dy - 12, x + dx + 18, y + dy + 12, fill=c.t["water_soft"], radius=12)
        c.text(x + dx, y + dy, str(dist[k]), 13, c.t["text"], path=MONO_BOLD)
    return c


def fig_table(theme):
    a, b = "horse", "ros"
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 or j == 0:
                dp[i][j] = i + j
            elif a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])
    assert dp[m][n] == 3
    path = {(0, 0), (1, 1), (2, 2), (3, 2), (4, 3), (5, 3)}
    c = Canvas(600, 330, theme)
    cell = 42
    x0 = (600 - (n + 2) * cell) / 2
    y0 = 12
    heads = ["", "∅"] + list(b)
    for j, h in enumerate(heads):
        c.text(x0 + j * cell + cell / 2, y0 + cell / 2, h, 16, c.t["text2"], path=MONO_BOLD)
    for i in range(m + 1):
        y = y0 + (i + 1) * cell
        c.text(x0 + cell / 2, y + cell / 2, "∅" if i == 0 else a[i - 1], 16, c.t["text2"], path=MONO_BOLD)
        for j in range(n + 1):
            x = x0 + (j + 1) * cell
            last = (i, j) == (m, n)
            fill = c.t["accent"] if last else (c.t["accent_soft"] if (i, j) in path else c.t["empty"])
            c.rect(x + 2, y + 2, x + cell - 2, y + cell - 2, fill=fill, radius=6)
            col = (255, 255, 255) if last else (c.t["text"] if (i, j) in path else c.t["text2"])
            c.text(x + cell / 2, y + cell / 2, str(dp[i][j]), 15, col, path=MONO_BOLD)
    return c



def fig_middle(theme):
    vals = [1, 2, 3, 4, 5, 6]
    steps = [(0, 0), (1, 2), (2, 4), (3, 6)]  # (slow, fast) positions; 6 = past the end
    c = Canvas(600, 330, theme)
    w, gap, x0 = 52, 22, 80
    for k, (sl, fa) in enumerate(steps):
        y = 34 + k * 66
        c.text(36, y, str(k), 14, c.t["text2"], path=MONO_BOLD)
        for i, v in enumerate(vals + ["∅"]):
            x = x0 + i * (w + gap)
            fill = c.t["accent"] if i == sl else c.t["empty"]
            out = c.t["water"] if i == fa else None
            col = (255, 255, 255) if i == sl else c.t["text"]
            c.rect(x, y - 20, x + w, y + 20, fill=fill, outline=out, width=4 if out else 1, radius=8)
            c.text(x + w / 2, y, str(v), 16, col, path=MONO_BOLD if v != "∅" else FONT)
            if i < len(vals):
                c.arrow(x + w + 3, y, x + w + gap - 3, y, c.t["line"], 2, 6)
    # Legend: a filled box moves one step, an outlined box two steps.
    c.rect(150, 292, 176, 312, fill=c.t["accent"], radius=5)
    c.text(196, 302, "×1", 14, c.t["text"], path=MONO_BOLD)
    c.rect(330, 292, 356, 312, fill=c.t["empty"], outline=c.t["water"], width=4, radius=5)
    c.text(376, 302, "×2", 14, c.t["text"], path=MONO_BOLD)
    return c


def fig_pascal(theme):
    rows = [[1]]
    for i in range(1, 5):
        rows.append([1] + [rows[-1][j - 1] + rows[-1][j] for j in range(1, i)] + [1])
    c = Canvas(600, 280, theme)
    dx, dy, r = 70, 56, 22
    pos = {}
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            pos[(i, j)] = (300 + (j - i / 2) * dx, 34 + i * dy)
    for a, b in [((3, 1), (4, 2)), ((3, 2), (4, 2))]:
        (x0, y0), (x1, y1) = pos[a], pos[b]
        edge(c, (x0, y0), (x1, y1), r, c.t["accent"], 3)
    for (i, j), (x, y) in pos.items():
        if (i, j) == (4, 2):
            f, o, col = c.t["accent"], c.t["accent"], (255, 255, 255)
        elif (i, j) in ((3, 1), (3, 2)):
            f, o, col = c.t["accent_soft"], c.t["accent"], c.t["text"]
        else:
            f, o, col = c.t["empty"], c.t["line"], c.t["text"]
        c.circle(x, y, r, fill=f, outline=o, width=2)
        c.text(x, y, str(rows[i][j]), 16, col, path=MONO_BOLD)
    return c


def fig_squares(theme):
    nums = [-4, -1, 0, 3, 10]
    res = [0, 1, 9, 16, 100]
    # Order in which the two-pointer loop writes each slot, from the back.
    order = {4: (4, 1), 3: (0, 2), 2: (3, 3), 1: (1, 4), 0: (2, 5)}  # slot -> (source index, step)
    c = Canvas(600, 300, theme)
    cell, gap = 80, 14
    x0 = (600 - (5 * cell + 4 * gap)) / 2
    cx = [x0 + i * (cell + gap) + cell / 2 for i in range(5)]
    for i, v in enumerate(nums):
        edge_col = c.t["accent"] if i in (0, 4) else c.t["line"]
        c.rect(cx[i] - cell / 2, 30, cx[i] + cell / 2, 78, fill=c.t["empty"], outline=edge_col,
               width=3 if i in (0, 4) else 1, radius=8)
        c.text(cx[i], 54, str(v), 18, c.t["text"], path=MONO_BOLD)
    c.text(cx[0], 16, "l", 14, c.t["accent"], path=MONO_BOLD)
    c.text(cx[4], 16, "r", 14, c.t["accent"], path=MONO_BOLD)
    for slot, (src, step) in order.items():
        col = c.t["accent"] if step <= 2 else c.t["text2"]
        c.arrow(cx[src], 82, cx[slot], 196, col, 3 if step <= 2 else 2, 10)
    for i, v in enumerate(res):
        step = order[i][1]
        first = step <= 2
        c.rect(cx[i] - cell / 2, 200, cx[i] + cell / 2, 248, fill=c.t["accent"] if first else c.t["accent_soft"], radius=8)
        c.text(cx[i], 224, str(v), 18, (255, 255, 255) if first else c.t["text"], path=MONO_BOLD)
        c.circle(cx[i], 272, 12, fill=c.t["water_soft"])
        c.text(cx[i], 272, str(step), 12, c.t["text"], path=MONO_BOLD)
    return c



def curve(c, a, b, lift, color, width=2, head=8):
    """A quadratic curve from a to b bulging up by lift, with an arrow head at b."""
    (x0, y0), (x1, y1) = a, b
    cx, cy = (x0 + x1) / 2, min(y0, y1) - lift
    pts = []
    for k in range(31):
        t = k / 30
        pts.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1,
                    (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1))
    c.line(pts[:-1], color, width)
    (px, py), (qx, qy) = pts[-3], pts[-1]
    c.arrow(px, py, qx, qy, color, width, head)


def rotated_bars(c, v, colors, marks):
    unit, bw, gap, base = 22, 50, 16, 250
    x0 = (600 - (len(v) * (bw + gap) - gap)) / 2
    xs = []
    for i, h in enumerate(v):
        x = x0 + i * (bw + gap)
        xs.append(x)
        c.rect(x, base - (h + 1) * unit, x + bw, base, fill=colors[i], radius=4)
        c.text(x + bw / 2, base - (h + 1) * unit - 12, str(h), 14, c.t["text"], path=MONO_BOLD)
        c.text(x + bw / 2, base + 16, str(i), 11, c.t["text2"], path=MONO)
    for i, label in marks.items():
        c.text(xs[i] + bw / 2, base + 36, label, 13, c.t["accent"], path=MONO_BOLD)
    return xs, bw, base, unit


def fig_rotated(theme):
    v = [4, 5, 6, 7, 0, 1, 2]
    c = Canvas(600, 300, theme)
    colors = [c.t["accent"]] * 4 + [c.t["water"]] * 3
    xs, bw, base, unit = rotated_bars(c, v, colors, {0: "lo", 3: "mid", 6: "hi"})
    # The left half [lo, mid] is sorted here.
    c.line([(xs[0], 34), (xs[3] + bw, 34)], c.t["accent"], 3)
    c.line([(xs[0], 34), (xs[0], 44)], c.t["accent"], 3)
    c.line([(xs[3] + bw, 34), (xs[3] + bw, 44)], c.t["accent"], 3)
    return c


def fig_rotated_min(theme):
    v = [4, 5, 6, 7, 0, 1, 2]
    c = Canvas(600, 300, theme)
    colors = [c.t["bar"]] * 7
    colors[4] = c.t["accent"]
    xs, bw, base, unit = rotated_bars(c, v, colors, {3: "mid", 6: "hi"})
    c.text(xs[5] + bw / 2, 40, "7 > 2", 15, c.t["text2"], path=MONO_BOLD)
    c.arrow(xs[3] + bw + 6, 70, xs[4] + bw / 2, 70, c.t["accent"], 3, 10)
    return c


def fig_temps(theme):
    t = [73, 74, 75, 71, 69, 72, 76, 73]
    ans = [1, 1, 4, 2, 1, 1, 0, 0]
    c = Canvas(600, 320, theme)
    unit, bw, gap, base = 9, 46, 22, 280
    x0 = (600 - (len(t) * (bw + gap) - gap)) / 2
    tops = []
    for i, h in enumerate(t):
        x = x0 + i * (bw + gap)
        top = base - (h - 60) * unit
        tops.append((x + bw / 2, top))
        warm = ans[i] == 0
        c.rect(x, top, x + bw, base, fill=c.t["bar"] if not warm else c.t["orange"], radius=4)
        c.text(x + bw / 2, top + 14, str(h), 13, c.t["text"], path=MONO_BOLD)
        c.text(x + bw / 2, base + 16, str(ans[i]), 13, c.t["accent"], path=MONO_BOLD)
    for i, k in enumerate(ans):
        if k:
            a, b = tops[i], tops[i + k]
            curve(c, (a[0], a[1] - 4), (b[0] - 6, b[1] - 4), 22 + 16 * k, c.t["accent"], 2, 8)
    return c


def fig_levels(theme):
    c = Canvas(600, 250, theme)
    cols = [c.t["accent"], c.t["water"], c.t["orange"]]
    lv = {0: 0, 1: 1, 2: 1, 5: 2, 6: 2}
    marks = {i: (cols[d] + (70,), cols[d]) for i, d in lv.items()}
    tree(c, [3, 9, 20, None, None, 15, 7], 230, 40, 150, 80, r=20, marks=marks)
    for d, label in enumerate(["[3]", "[9, 20]", "[15, 7]"]):
        c.text(470, 40 + d * 80, label, 16, cols[d], anchor="lm", path=MONO_BOLD)
    return c


def fig_kth(theme):
    c = Canvas(600, 300, theme)
    values = [5, 3, 6, 2, 4, None, None, 1]
    order = {7: 1, 3: 2, 1: 3, 4: 4, 0: 5, 2: 6}
    marks = {1: (c.t["accent"], c.t["accent"])}
    pos = tree(c, values, 300, 40, 200, 75, r=20, marks=marks)
    x, y = pos[1]
    c.text(x, y, "3", 15, (255, 255, 255), path=MONO_BOLD)
    for idx, k in order.items():
        x, y = pos[idx]
        c.circle(x + 22, y - 18, 10, fill=c.t["water_soft"])
        c.text(x + 22, y - 18, str(k), 11, c.t["text"], path=MONO_BOLD)
    return c


def fig_word_grid(theme):
    board = [list("ABCE"), list("SFCS"), list("ADEE")]
    path = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1)]
    c = Canvas(600, 280, theme)
    cell = 76
    x0, y0 = (600 - 4 * cell) / 2, 26
    fills = {p: c.t["accent_soft"] for p in path}
    grid(c, board, x0, y0, cell, fills=fills, size=22)
    centre = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = centre(a), centre(b)
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        c.arrow(xa + dx / L * 20, ya + dy / L * 20, xb - dx / L * 20, yb - dy / L * 20, c.t["accent"], 3, 10)
    for k, p in enumerate(path):
        x, y = centre(p)
        c.circle(x - 24, y - 24, 9, fill=c.t["accent"])
        c.text(x - 24, y - 24, str(k + 1), 10, (255, 255, 255), path=MONO_BOLD)
    return c



def fig_lis(theme):
    v = [10, 9, 2, 5, 3, 7, 101, 18]
    pick = [2, 3, 5, 6]
    rank = {x: k + 1 for k, x in enumerate(sorted(set(v)))}
    c = Canvas(600, 300, theme)
    unit, bw, gap, base = 26, 46, 22, 250
    x0 = (600 - (len(v) * (bw + gap) - gap)) / 2
    tops = {}
    for i, x in enumerate(v):
        left = x0 + i * (bw + gap)
        top = base - rank[x] * unit
        tops[i] = (left + bw / 2, top)
        c.rect(left, top, left + bw, base, fill=c.t["accent"] if i in pick else c.t["bar"], radius=4)
        c.text(left + bw / 2, top - 12, str(x), 14, c.t["text"], path=MONO_BOLD)
        c.text(left + bw / 2, base + 16, str(i), 11, c.t["text2"], path=MONO)
    return c


def fig_unique_paths(theme):
    m, n = 3, 7
    ways = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            ways[i][j] = ways[i - 1][j] + ways[i][j - 1]
    c = Canvas(600, 260, theme)
    cell = 72
    x0, y0 = (600 - n * cell) / 2, 22
    fills = {(0, 0): c.t["accent_soft"], (m - 1, n - 1): c.t["accent"]}
    grid(c, ways, x0, y0, cell, fills=fills, size=18)
    xe, ye = x0 + (n - 1) * cell + cell / 2, y0 + (m - 1) * cell + cell / 2
    c.text(xe, ye, "28", 18, (255, 255, 255), path=MONO_BOLD)
    # The last cell is the sum of the one above (7) and the one to the left (21).
    c.arrow(xe, ye - cell + 20, xe, ye - cell / 2 + 1, c.t["text2"], 3, 9)
    c.arrow(xe - cell + 24, ye, xe - cell / 2 + 1, ye, c.t["text2"], 3, 9)
    c.text(x0 + cell / 2, y0 + 3 * cell + 14, "start", 13, c.t["text2"], path=MONO)
    c.text(xe, y0 + 3 * cell + 14, "finish", 13, c.t["accent"], path=MONO_BOLD)
    return c


def fig_jump(theme):
    v = [3, 2, 1, 0, 4]
    c = Canvas(600, 250, theme)
    cell = 84
    x0, y = (600 - len(v) * cell) / 2, 150
    for i, k in enumerate(v):
        x = x0 + i * cell
        fill = c.t["danger_soft"] if k == 0 else (c.t["empty"] if i == len(v) - 1 else c.t["accent_soft"])
        c.rect(x + 4, y, x + cell - 4, y + cell - 8, fill=fill, radius=8)
        c.text(x + cell / 2, y + (cell - 8) / 2, str(k), 22,
               c.t["danger"] if k == 0 else c.t["text"], path=MONO_BOLD)
        c.text(x + cell / 2, y + cell + 8, str(i), 11, c.t["text2"], path=MONO)
    centre = lambda i: x0 + i * cell + cell / 2
    for i, k in enumerate(v[:3]):
        for d in range(1, k + 1):
            col = c.t["danger"] if i + d == 3 else c.t["accent"]
            curve(c, (centre(i) + 6, y - 4), (centre(i + d) - 6, y - 4), 14 + 22 * d, col, 2, 8)
    xl = centre(4)
    c.text(xl, y - 30, "✗", 26, c.t["danger"], path=FONT_BOLD)
    return c


def fig_oceans(theme):
    h = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    m, n = 5, 5

    def climb(starts):
        seen, stack = set(starts), list(starts)
        while stack:
            r, cc = stack.pop()
            for a, b in ((r + 1, cc), (r - 1, cc), (r, cc + 1), (r, cc - 1)):
                if 0 <= a < m and 0 <= b < n and (a, b) not in seen and h[a][b] >= h[r][cc]:
                    seen.add((a, b))
                    stack.append((a, b))
        return seen

    pac = climb([(0, j) for j in range(n)] + [(i, 0) for i in range(m)])
    atl = climb([(m - 1, j) for j in range(n)] + [(i, n - 1) for i in range(m)])
    c = Canvas(600, 330, theme)
    cell, band = 54, 16
    x0, y0 = (600 - n * cell) / 2, 36
    fills = {}
    for i in range(m):
        for j in range(n):
            if (i, j) in pac and (i, j) in atl:
                fills[(i, j)] = c.t["success"] + (150,)
            elif (i, j) in pac:
                fills[(i, j)] = c.t["water"] + (90,)
            elif (i, j) in atl:
                fills[(i, j)] = c.t["orange"] + (90,)
    grid(c, h, x0, y0, cell, fills=fills, size=17)
    W, H = n * cell, m * cell
    c.rect(x0 - band - 4, y0 - band - 4, x0 + W, y0 - 4, fill=c.t["water"], radius=4)
    c.rect(x0 - band - 4, y0 - band - 4, x0 - 4, y0 + H, fill=c.t["water"], radius=4)
    c.rect(x0, y0 + H + 4, x0 + W + band + 4, y0 + H + band + 4, fill=c.t["orange"], radius=4)
    c.rect(x0 + W + 4, y0, x0 + W + band + 4, y0 + H + band + 4, fill=c.t["orange"], radius=4)
    c.text(x0 - band - 14, y0 + H / 2, "Pacific", 13, c.t["water"], anchor="rm", path=FONT_BOLD)
    c.text(x0 + W + band + 14, y0 + H / 2, "Atlantic", 13, c.t["orange"], anchor="lm", path=FONT_BOLD)
    return c


def fig_surrounded(theme):
    before = [list("XXXX"), list("XOOX"), list("XXOX"), list("XOXX")]
    after = [list("XXXX"), list("XXXX"), list("XXXX"), list("XOXX")]
    c = Canvas(600, 260, theme)
    cell = 54
    y0 = 22
    xa, xb = 40, 600 - 40 - 4 * cell
    fa = {(1, 1): c.t["danger_soft"], (1, 2): c.t["danger_soft"], (2, 2): c.t["danger_soft"],
          (3, 1): c.t["water_soft"]}
    fb = {(1, 1): c.t["accent_soft"], (1, 2): c.t["accent_soft"], (2, 2): c.t["accent_soft"],
          (3, 1): c.t["water_soft"]}
    grid(c, before, xa, y0, cell, fills=fa, size=20)
    grid(c, after, xb, y0, cell, fills=fb, size=20)
    c.arrow(xa + 4 * cell + 22, y0 + 2 * cell, xb - 22, y0 + 2 * cell, c.t["accent"], 3, 12)
    return c



def fig_min_path(theme):
    g = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
    path = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    c = Canvas(600, 270, theme)
    cell = 76
    x0, y0 = (600 - 3 * cell) / 2, 20
    grid(c, g, x0, y0, cell, fills={p: c.t["accent_soft"] for p in path}, size=22)
    centre = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = centre(a), centre(b)
        dx, dy = (xb - xa) / cell, (yb - ya) / cell
        c.arrow(xa + dx * 18, ya + dy * 18, xb - dx * 18, yb - dy * 18, c.t["accent"], 3, 10)
    c.text(x0 + 3 * cell + 24, y0 + 1.5 * cell, "= 7", 20, c.t["accent"], anchor="lm", path=MONO_BOLD)
    return c


def fig_lcs(theme):
    a, b = "abcde", "ace"
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            dp[i][j] = dp[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(dp[i - 1][j], dp[i][j - 1])
    rows = [["", ""] + list(b)] + [[""] + dp[0]] + [[a[i - 1]] + dp[i] for i in range(1, len(a) + 1)]
    c = Canvas(600, 310, theme)
    cell = 40
    x0, y0 = (600 - 5 * cell) / 2, 14
    hits = [(2, 2), (4, 3), (6, 4)]
    fills = {(0, j): c.t["bg"] for j in range(5)}
    fills.update({(i, 0): c.t["bg"] for i in range(7)})
    fills.update({p: c.t["accent_soft"] for p in hits})
    fills[(6, 4)] = c.t["accent"]
    grid(c, rows, x0, y0, cell, fills=fills, size=16)
    x, y = x0 + 4 * cell + cell / 2, y0 + 6 * cell + cell / 2
    c.text(x, y, "3", 16, (255, 255, 255), path=MONO_BOLD)
    for (i1, j1), (i2, j2) in zip(hits, hits[1:]):
        xa, ya = x0 + j1 * cell + cell / 2, y0 + i1 * cell + cell / 2
        xb, yb = x0 + j2 * cell + cell / 2, y0 + i2 * cell + cell / 2
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        c.arrow(xa + ux * 14, ya + uy * 14, xb - ux * 16, yb - uy * 16, c.t["accent"], 2, 8)
    c.text(x0 + 5 * cell + 20, y0 + 3.5 * cell, '"ace"', 16, c.t["accent"], anchor="lm", path=MONO_BOLD)
    return c


def fig_colors(theme):
    v = [0, 0, 1, 1, 2, 0, 1, 2, 2]
    low, mid, high = 2, 4, 6
    c = Canvas(600, 200, theme)
    cell = 56
    x0, y = (600 - len(v) * cell) / 2, 40
    col = {0: c.t["danger"], 1: c.t["bar"], 2: c.t["water"]}
    for i, k in enumerate(v):
        x = x0 + i * cell
        unseen = mid <= i <= high
        c.rect(x + 3, y, x + cell - 3, y + cell - 6, fill=c.t["empty"] if unseen else col[k],
               outline=col[k] if unseen else None, width=3, radius=8)
        c.text(x + cell / 2, y + (cell - 6) / 2, str(k), 20,
               c.t["text"] if unseen or k == 1 else (255, 255, 255), path=MONO_BOLD)
    for name, i in (("low", low), ("mid", mid), ("high", high)):
        x = x0 + i * cell + cell / 2
        c.arrow(x, y + cell + 38, x, y + cell + 4, c.t["accent"], 2, 8)
        c.text(x, y + cell + 52, name, 14, c.t["accent"], path=MONO_BOLD)
    return c


def fig_duplicate(theme):
    nums = [1, 3, 4, 2, 2]
    c = Canvas(600, 230, theme)
    y = 120
    pos = {0: (70, y), 1: (180, y), 3: (290, y), 2: (400, y), 4: (530, y)}
    r = 24
    for i in (0, 1, 3):
        edge(c, pos[i], pos[nums[i]], r, c.t["text2"], 2)
    (x2, _), (x4, _) = pos[2], pos[4]
    curve(c, (x2 + 14, y - 20), (x4 - 14, y - 20), 40, c.t["accent"], 3, 10)
    curve(c, (x4 - 14, y + 20), (x2 + 14, y + 20), -40, c.t["accent"], 3, 10)
    for i, (x, yy) in pos.items():
        if i == 2:
            node(c, x, yy, i, r, fill=c.t["danger_soft"], outline=c.t["danger"])
        else:
            node(c, x, yy, i, r)
    c.text(400, y + 82, "nums[3] = nums[4] = 2", 13, c.t["text2"], path=MONO)
    return c


def fig_window(theme):
    v = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    c = Canvas(600, 300, theme)
    cw, ch, gap = 54, 34, 7
    x0 = (600 - len(v) * cw - 70) / 2
    for row in range(len(v) - k + 1):
        y = 12 + row * (ch + gap)
        win = v[row:row + k]
        best = row + win.index(max(win))
        for i, x in enumerate(v):
            left = x0 + i * cw
            inside = row <= i < row + k
            fill = c.t["accent"] if i == best else (c.t["accent_soft"] if inside else c.t["empty"])
            c.rect(left + 2, y, left + cw - 2, y + ch, fill=fill, radius=6)
            color = (255, 255, 255) if i == best else (c.t["text"] if inside else c.t["text2"])
            c.text(left + cw / 2, y + ch / 2, str(x), 15, color, path=MONO_BOLD)
        c.text(x0 + len(v) * cw + 20, y + ch / 2, "→ " + str(max(win)), 16, c.t["accent"], anchor="lm",
               path=MONO_BOLD)
    return c



def fig_min_window(theme):
    text = "ADOBECODEBANC"
    c = Canvas(600, 200, theme)
    cell = 42
    x0, y = (600 - len(text) * cell) / 2, 70
    for i, ch in enumerate(text):
        x = x0 + i * cell
        hit = ch in "ABC"
        best = 9 <= i <= 12
        fill = c.t["accent"] if best and hit else (c.t["accent_soft"] if best else (c.t["water_soft"] if hit else c.t["empty"]))
        c.rect(x + 2, y, x + cell - 2, y + cell, fill=fill, radius=6)
        c.text(x + cell / 2, y + cell / 2, ch, 18, (255, 255, 255) if best and hit else c.t["text"], path=MONO_BOLD)
        c.text(x + cell / 2, y + cell + 14, str(i), 10, c.t["text2"], path=MONO)
    # The first covering window, ADOBEC, above; the best one, BANC, below.
    xa, xb = x0 + 2, x0 + 6 * cell - 2
    c.line([(xa, y - 10), (xa, y - 18), (xb, y - 18), (xb, y - 10)], c.t["text2"], 2)
    c.text((xa + xb) / 2, y - 32, "ADOBEC · 6", 13, c.t["text2"], path=MONO_BOLD)
    xa, xb = x0 + 9 * cell + 2, x0 + 13 * cell - 2
    yb = y + cell + 30
    c.line([(xa, yb - 8), (xa, yb), (xb, yb), (xb, yb - 8)], c.t["accent"], 3)
    c.text((xa + xb) / 2, yb + 16, "BANC · 4", 14, c.t["accent"], path=MONO_BOLD)
    return c


def fig_max_path(theme):
    c = Canvas(600, 250, theme)
    on = (c.t["accent"], c.t["accent"])
    vals = [-10, 9, 20, None, None, 15, 7]
    pos = tree(c, vals, 260, 40, 150, 80, r=22, marks={2: on, 5: on, 6: on})
    for i in (2, 5, 6):
        x, y = pos[i]
        c.circle(x, y, 20, fill=c.t["accent"])
        c.text(x, y, str(vals[i]), 15, (255, 255, 255), path=MONO_BOLD)
    c.text(470, 170, "15 + 20 + 7", 15, c.t["text2"], anchor="lm", path=MONO_BOLD)
    c.text(470, 198, "= 42", 20, c.t["accent"], anchor="lm", path=MONO_BOLD)
    return c


def fig_build(theme):
    c = Canvas(600, 220, theme)
    cell = 56
    x0 = 150
    rows = [("preorder", [3, 9, 20, 15, 7], {0: "root", 1: "left", 2: "right", 3: "right", 4: "right"}),
            ("inorder", [9, 3, 15, 20, 7], {0: "left", 1: "root", 2: "right", 3: "right", 4: "right"})]
    col = {"root": c.t["accent"], "left": c.t["water"], "right": c.t["orange"]}
    for r, (name, vals, part) in enumerate(rows):
        y = 40 + r * 90
        c.text(x0 - 20, y + cell / 2, name, 15, c.t["text2"], anchor="rm", path=MONO_BOLD)
        for i, v in enumerate(vals):
            x = x0 + i * cell
            c.rect(x + 3, y, x + cell - 3, y + cell - 6, fill=col[part[i]] + (200,), radius=8)
            c.text(x + cell / 2, y + (cell - 6) / 2, str(v), 18, (255, 255, 255), path=MONO_BOLD)
    x = x0 + 5 * cell + 24
    for k, (name, label) in enumerate([("root", "root"), ("left", "left subtree"), ("right", "right subtree")]):
        c.rect(x, 52 + k * 40, x + 16, 68 + k * 40, fill=col[name], radius=4)
        c.text(x + 26, 60 + k * 40, label, 13, c.t["text"], anchor="lm", path=FONT)
    return c


def fig_diameter(theme):
    c = Canvas(600, 260, theme)
    on = (c.t["accent_soft"], c.t["accent"])
    off = (c.t["empty"], c.t["bar"])
    pos = tree(c, [1, 2, 3, 4, 5], 300, 40, 170, 85, r=22, marks={0: on, 1: on, 2: on, 3: on, 4: off})
    for a, b in [(3, 1), (1, 0), (0, 2)]:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        c.line([(xa + ux * 22, ya + uy * 22), (xb - ux * 22, yb - uy * 22)], c.t["accent"], 4)
    c.text(520, 210, "3 edges", 16, c.t["accent"], path=MONO_BOLD)
    return c



def fig_balanced(theme):
    c = Canvas(600, 260, theme)
    tree(c, [3, 9, 20, None, None, 15, 7], 150, 40, 100, 70, r=17)
    bad = {0: (c.t["danger_soft"], c.t["danger"])}
    tree(c, [1, 2, 2, 3, 3, None, None, 4, 4], 445, 30, 150, 62, r=15, marks=bad)
    verdict(c, 150, 230, True)
    verdict(c, 440, 236, False)
    c.line([(300, 20), (300, 240)], c.t["line"], 1)
    return c


def fig_path_sum(theme):
    c = Canvas(600, 290, theme)
    vals = [None] * 15
    for i, v in {0: 5, 1: 4, 2: 8, 3: 11, 5: 13, 6: 4, 7: 7, 8: 2, 14: 1}.items():
        vals[i] = v
    on = (c.t["accent_soft"], c.t["accent"])
    pos = tree(c, vals, 270, 34, 200, 72, r=19, marks={0: on, 1: on, 3: on, 8: on})
    for a, b in [(0, 1), (1, 3), (3, 8)]:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        c.line([(xa + ux * 19, ya + uy * 19), (xb - ux * 19, yb - uy * 19)], c.t["accent"], 4)
    c.text(510, 250, "5+4+11+2", 13, c.t["text2"], path=MONO_BOLD)
    c.text(510, 274, "= 22", 17, c.t["accent"], path=MONO_BOLD)
    return c


def fig_nth(theme):
    c = Canvas(600, 210, theme)
    y, r = 110, 22
    xs = [70 + i * 95 for i in range(5)]
    for i in range(4):
        if i == 2:
            continue
        edge(c, (xs[i], y), (xs[i + 1], y), r, c.t["text2"], 2)
    c.line([(xs[2] + r, y), (xs[3] - r - 2, y)], c.t["line"], 2)
    curve(c, (xs[2] + 8, y - r), (xs[4] - 8, y - r - 2), 44, c.t["accent"], 3, 10)
    c.arrow(xs[4] + r + 2, y, xs[4] + r + 30, y, c.t["text2"], 2, 8)
    c.text(xs[4] + r + 46, y, "∅", 18, c.t["text2"], path=FONT)
    for i, v in enumerate([1, 2, 3, 4, 5]):
        if i == 3:
            node(c, xs[i], y, v, r, fill=c.t["danger_soft"], outline=c.t["danger"])
            c.line([(xs[i] - 14, y - 14), (xs[i] + 14, y + 14)], c.t["danger"], 3)
        else:
            node(c, xs[i], y, v, r)
    for name, i in (("slow", 2), ("fast", 4)):
        c.arrow(xs[i], y + 68, xs[i], y + r + 6, c.t["accent"], 2, 8)
        c.text(xs[i], y + 82, name, 14, c.t["accent"], path=MONO_BOLD)
    c.text(xs[3], y + 50, "n = 2", 13, c.t["danger"], path=MONO_BOLD)
    return c


def fig_add_two(theme):
    c = Canvas(600, 250, theme)
    cell = 60
    x0 = 220
    rows = [("l1", [2, 4, 3], c.t["accent_soft"]), ("l2", [5, 6, 4], c.t["water_soft"]), ("", [7, 0, 8], c.t["accent"])]
    for r, (name, digits, fill) in enumerate(rows):
        y = 34 + r * 70 + (14 if r == 2 else 0)
        c.text(x0 - 30, y + cell / 2 - 4, name, 15, c.t["text2"], anchor="rm", path=MONO_BOLD)
        for i, d in enumerate(digits):
            x = x0 + i * (cell + 24)
            c.rect(x, y, x + cell, y + cell - 8, fill=fill, radius=10)
            c.text(x + cell / 2, y + (cell - 8) / 2, str(d), 22, (255, 255, 255) if r == 2 else c.t["text"],
                   path=MONO_BOLD)
            if i < 2:
                c.arrow(x + cell + 4, y + (cell - 8) / 2, x + cell + 20, y + (cell - 8) / 2, c.t["line"], 2, 6)
    c.line([(x0 - 10, 34 + 2 * 70), (x0 + 3 * (cell + 24) - 14, 34 + 2 * 70)], c.t["text2"], 2)
    c.text(x0 + (cell + 24) * 2 + cell / 2, 22, "+1", 13, c.t["orange"], path=MONO_BOLD)
    c.text(x0 + 3 * (cell + 24) + 10, 34 + 2 * 70 + 40, "807", 18, c.t["accent"], anchor="lm", path=MONO_BOLD)
    c.text(x0 + 3 * (cell + 24) + 10, 34 + 30, "342", 15, c.t["text2"], anchor="lm", path=MONO_BOLD)
    c.text(x0 + 3 * (cell + 24) + 10, 34 + 100, "465", 15, c.t["text2"], anchor="lm", path=MONO_BOLD)
    return c


def fig_queens(theme):
    n, cols = 4, [1, 3, 0, 2]
    c = Canvas(600, 280, theme)
    cell = 62
    x0, y0 = (600 - n * cell) / 2, 14
    fills = {(i, j): (c.t["bar"] if (i + j) % 2 else c.t["empty"]) for i in range(n) for j in range(n)}
    grid(c, [[""] * n for _ in range(n)], x0, y0, cell, fills=fills)
    for r, col in enumerate(cols):
        x, y = x0 + col * cell + cell / 2, y0 + r * cell + cell / 2
        c.circle(x, y, 20, fill=c.t["accent"])
        c.text(x, y, "Q", 18, (255, 255, 255), path=FONT_BOLD)
    return c


def fig_balloons(theme):
    a = [1, 3, 1, 5, 8, 1]
    c = Canvas(600, 250, theme)
    y, r = 100, 30
    xs = [60 + i * 96 for i in range(len(a))]
    for i, v in enumerate(a):
        x = xs[i]
        if i in (0, len(a) - 1):
            c.circle(x, y, r, fill=c.t["empty"], outline=c.t["line"], width=2)
            col = c.t["text2"]
        elif i == 4:
            c.circle(x, y, r, fill=c.t["accent"])
            col = (255, 255, 255)
        else:
            c.circle(x, y, r, fill=c.t["water_soft"], outline=c.t["water"], width=2)
            col = c.t["text"]
        c.line([(x, y + r), (x - 4, y + r + 26)], c.t["line"], 2)
        c.text(x, y, str(v), 20, col, path=MONO_BOLD)
    for name, i in (("l", 0), ("k", 4), ("r", 5)):
        c.text(xs[i], y + r + 44, name, 16, c.t["accent"] if name == "k" else c.t["text2"], path=MONO_BOLD)
    c.line([(xs[1] - r, 40), (xs[1] - r, 32), (xs[3] + r, 32), (xs[3] + r, 40)], c.t["water"], 3)
    c.text((xs[1] + xs[3]) / 2, 18, "dp[l][k]", 14, c.t["water"], path=MONO_BOLD)
    c.text(300, 226, "a[l] · a[k] · a[r]  — k bursts last", 14, c.t["accent"], path=MONO_BOLD)
    return c


def fig_ladder(theme):
    words = ["hit", "hot", "dot", "dog", "cog"]
    c = Canvas(600, 150, theme)
    bw, gap = 88, 26
    x0, y = (600 - (5 * bw + 4 * gap)) / 2, 50
    for k, w in enumerate(words):
        x = x0 + k * (bw + gap)
        end = k in (0, 4)
        c.rect(x, y, x + bw, y + 50, fill=c.t["accent_soft"] if end else c.t["empty"], radius=10)
        changed = None if k == 0 else next(i for i in range(3) if w[i] != words[k - 1][i])
        for i, ch in enumerate(w):
            c.text(x + 22 + i * 22, y + 25, ch, 22, c.t["accent"] if i == changed else c.t["text"], path=MONO_BOLD)
        if k < 4:
            c.arrow(x + bw + 4, y + 25, x + bw + gap - 4, y + 25, c.t["text2"], 2, 7)
        c.text(x + bw / 2, y + 70, str(k + 1), 12, c.t["text2"], path=MONO)
    return c



# ------------------------------------------------------- problems 94–168

def dashed(c, a, b, color, width=3, dash=8):
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0)
    k = 0
    while k * dash < L:
        t0, t1 = k * dash / L, min(1, (k + 0.6) * dash / L)
        c.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], color, width)
        k += 1


def axis(c, X, lo, hi, y, every=1):
    c.line([(X(lo) - 8, y), (X(hi) + 8, y)], c.t["line"], 2)
    for v in range(lo, hi + 1):
        c.line([(X(v), y - 4), (X(v), y + 4)], c.t["line"], 1)
        if v % every == 0:
            c.text(X(v), y + 16, str(v), 11, c.t["text2"], path=MONO)


def span(c, X, s, e, y, fill, label=True, h=9):
    c.rect(X(s), y - h, X(e), y + h, fill=fill, radius=h)
    if label:
        c.text(X(s), y - 18, str(s), 11, c.t["text2"], path=MONO)
        c.text(X(e), y - 18, str(e), 11, c.t["text2"], path=MONO)


def cells(c, values, x0, y, w, fills=None, colors=None, size=18, h=None, idx=False):
    h = h or w
    for i, v in enumerate(values):
        x = x0 + i * w
        c.rect(x + 2, y, x + w - 2, y + h, fill=(fills or {}).get(i, c.t["empty"]), radius=7)
        c.text(x + w / 2, y + h / 2, str(v), size, (colors or {}).get(i, c.t["text"]), path=MONO_BOLD)
        if idx:
            c.text(x + w / 2, y + h + 12, str(i), 10, c.t["text2"], path=MONO)


def white(c):
    return (255, 255, 255)


def fig_non_overlap(theme):
    c = Canvas(600, 230, theme)
    X = lambda v: 120 + v * 90
    rows = [((1, 2), 40, False), ((2, 3), 40, False), ((3, 4), 40, False), ((1, 3), 100, True)]
    for (s, e), y, bad in rows:
        if bad:
            c.rect(X(s), y - 9, X(e), y + 9, fill=c.t["danger_soft"], outline=c.t["danger"], width=2, radius=9)
            dashed(c, (X(s) + 4, y), (X(e) - 4, y), c.t["danger"], 2)
            c.text(X(e) + 30, y, "✗", 22, c.t["danger"], path=FONT_BOLD)
        else:
            c.rect(X(s) + 3, y - 9, X(e) - 3, y + 9, fill=c.t["accent"], radius=9)
    axis(c, X, 0, 5, 170)
    return c


def fig_insert(theme):
    c = Canvas(600, 250, theme)
    X = lambda v: 40 + v * 31
    for s, e in [(1, 2), (3, 5), (6, 7), (8, 10), (12, 16)]:
        c.rect(X(s), 31, X(e), 49, fill=c.t["bar"], radius=9)
    c.rect(X(4), 71, X(8), 89, fill=c.t["accent_soft"], outline=c.t["accent"], width=2, radius=9)
    c.arrow(300, 106, 300, 128, c.t["accent"], 3, 9)
    for s, e in [(1, 2), (3, 10), (12, 16)]:
        on = (s, e) == (3, 10)
        c.rect(X(s), 146, X(e), 164, fill=c.t["accent"] if on else c.t["bar"], radius=9)
    axis(c, X, 0, 17, 205)
    return c


def fig_rotate_array(theme):
    c = Canvas(600, 220, theme)
    w, x0 = 64, (600 - 7 * 64) / 2
    moved = {4: c.t["accent_soft"], 5: c.t["accent_soft"], 6: c.t["accent_soft"]}
    cells(c, [1, 2, 3, 4, 5, 6, 7], x0, 28, w, fills=moved, idx=False)
    c.arrow(300, 106, 300, 130, c.t["accent"], 3, 9)
    cells(c, [5, 6, 7, 1, 2, 3, 4], x0, 146, w, fills={0: c.t["accent_soft"], 1: c.t["accent_soft"], 2: c.t["accent_soft"]})
    return c


def fig_zeroes(theme):
    a = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    b = [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
    c = Canvas(600, 230, theme)
    cell = 56
    zero_a = {(i, j): c.t["danger_soft"] for i in range(3) for j in range(4) if a[i][j] == 0}
    zero_b = {(i, j): c.t["danger_soft"] for i in range(3) for j in range(4) if b[i][j] == 0}
    grid(c, a, 30, 30, cell, fills=zero_a)
    c.arrow(278, 114, 318, 114, c.t["accent"], 3, 10)
    grid(c, b, 346, 30, cell, fills=zero_b)
    return c


def fig_max_square(theme):
    m = ["10100", "10111", "11111", "10010"]
    c = Canvas(600, 260, theme)
    cell = 56
    x0, y0 = (600 - 5 * cell) / 2, 18
    fills = {(i, j): c.t["accent_soft"] for i in range(4) for j in range(5) if m[i][j] == "1"}
    for p in [(1, 2), (1, 3), (2, 2), (2, 3)]:
        fills[p] = c.t["accent"]
    grid(c, [list(r) for r in m], x0, y0, cell, fills=fills)
    for i, j in [(1, 2), (1, 3), (2, 2), (2, 3)]:
        c.text(x0 + j * cell + cell / 2, y0 + i * cell + cell / 2, "1", 16, white(c), path=MONO_BOLD)
    c.text(x0 + 5 * cell + 50, y0 + 2 * cell, "2 × 2", 17, c.t["accent"], path=MONO_BOLD)
    return c


def fig_matrix_search(theme):
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    c = Canvas(600, 290, theme)
    cell = 50
    x0 = (600 - 4 * cell) / 2
    grid(c, m, x0, 14, cell, fills={(0, 1): c.t["accent"]}, size=15)
    c.text(x0 + 1.5 * cell, 14 + cell / 2, "3", 15, white(c), path=MONO_BOLD)
    c.arrow(300, 176, 300, 196, c.t["accent"], 3, 9)
    flat = [x for r in m for x in r]
    w = 46
    fx = (600 - 12 * w) / 2
    fills = {1: c.t["accent"]}
    for k in range(12):
        if k != 1:
            fills[k] = c.t["empty"]
    cells(c, flat, fx, 210, w, fills=fills, colors={1: white(c)}, size=13, h=40, idx=True)
    return c


def fig_right_view(theme):
    c = Canvas(600, 240, theme)
    on = (c.t["accent"], c.t["accent"])
    vals = [1, 2, 3, None, 5, None, 4]
    pos = tree(c, vals, 260, 40, 160, 80, r=21, marks={0: on, 2: on, 6: on})
    for i in (0, 2, 6):
        x, y = pos[i]
        c.text(x, y, str(vals[i]), 15, white(c), path=MONO_BOLD)
        c.arrow(560, y, x + 30, y, c.t["accent"] if True else c.t["line"], 2, 9)
    c.circle(572, 120, 10, outline=c.t["accent"], width=3)
    c.circle(572, 120, 3, fill=c.t["accent"])
    return c


def fig_sudoku(theme):
    b = ["83..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1", "7...2...6", ".6....28.", "...419..5",
         "....8..79"]
    c = Canvas(600, 300, theme)
    cell = 30
    x0, y0 = (600 - 9 * cell) / 2, 15
    bad = {(0, 0), (3, 0)}
    for i in range(9):
        for j in range(9):
            x, y = x0 + j * cell, y0 + i * cell
            fill = c.t["danger"] if (i, j) in bad else (c.t["danger_soft"] if j == 0 else c.t["empty"])
            c.rect(x + 1, y + 1, x + cell - 1, y + cell - 1, fill=fill, radius=3)
            if b[i][j] != ".":
                c.text(x + cell / 2, y + cell / 2, b[i][j], 14, white(c) if (i, j) in bad else c.t["text"], path=MONO_BOLD)
    for k in range(0, 10, 3):
        c.line([(x0 + k * cell, y0), (x0 + k * cell, y0 + 9 * cell)], c.t["text2"], 2)
        c.line([(x0, y0 + k * cell), (x0 + 9 * cell, y0 + k * cell)], c.t["text2"], 2)
    c.text(x0 + 9 * cell + 40, y0 + 2 * cell, "✗", 28, c.t["danger"], path=FONT_BOLD)
    return c


def fig_swim(theme):
    g = [[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]
    path = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (2, 3), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0),
            (4, 1), (4, 2), (4, 3), (4, 4)]
    c = Canvas(600, 300, theme)
    cell = 54
    x0, y0 = 60, 15
    fills = {p: c.t["water_soft"] for p in path}
    fills[(2, 4)] = c.t["accent"]
    grid(c, g, x0, y0, cell, fills=fills, size=15)
    c.text(x0 + 4 * cell + cell / 2, y0 + 2 * cell + cell / 2, "16", 15, white(c), path=MONO_BOLD)
    ctr = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = ctr(a), ctr(b)
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        c.circle(mx, my, 3, fill=c.t["water"])
    c.text(450, 150, "t = 16", 22, c.t["accent"], path=MONO_BOLD)
    return c


def fig_lca_bst(theme):
    c = Canvas(600, 285, theme)
    vals = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    pq = (c.t["accent_soft"], c.t["accent"])
    off = (c.t["empty"], c.t["bar"])
    marks = {i: off for i in range(len(vals))}
    marks[1] = marks[2] = pq
    marks[0] = (c.t["accent"], c.t["accent"])
    pos = tree(c, vals, 300, 34, 220, 70, r=20, marks=marks)
    x, y = pos[0]
    c.text(x, y, "6", 15, white(c), path=MONO_BOLD)
    for i, s in ((1, "p"), (2, "q")):
        x, y = pos[i]
        c.text(x + (-34 if i == 1 else 34), y - 6, s, 15, c.t["accent"], path=MONO_BOLD)
    return c


def fig_subtree(theme):
    c = Canvas(600, 270, theme)
    on = (c.t["accent_soft"], c.t["accent"])
    off = (c.t["empty"], c.t["bar"])
    tree(c, [4, 1, 2], 300, 40, 50, 60, r=17)
    tree(c, [3, 4, 5, 1, 2], 120, 40, 90, 60, r=17, marks={0: off, 2: off, 1: on, 3: on, 4: on})
    bad = (c.t["danger_soft"], c.t["danger"])
    vals = [3, 4, 5, 1, 2, None, None, None, None, 0]
    tree(c, vals, 480, 40, 90, 60, r=17, marks={0: off, 2: off, 1: on, 3: on, 4: on, 9: bad})
    verdict(c, 120, 248, True)
    verdict(c, 400, 248, False)
    c.line([(210, 30), (210, 240)], c.t["line"], 1)
    c.line([(390, 30), (390, 240)], c.t["line"], 1)
    return c


def fig_symmetric(theme):
    c = Canvas(600, 240, theme)
    tree(c, [1, 2, 2, 3, 4, 4, 3], 150, 40, 120, 70, r=18)
    dashed(c, (150, 62), (150, 200), c.t["accent"], 2)
    bad = (c.t["danger_soft"], c.t["danger"])
    tree(c, [1, 2, 2, None, 3, None, 3], 450, 40, 120, 70, r=18, marks={4: bad, 6: bad})
    dashed(c, (450, 62), (450, 200), c.t["line"], 2)
    verdict(c, 150, 222, True)
    verdict(c, 450, 222, False)
    return c


def fig_good_nodes(theme):
    c = Canvas(600, 240, theme)
    vals = [3, 1, 4, 3, None, 1, 5]
    good = {0, 2, 3, 6}
    on = (c.t["accent"], c.t["accent"])
    off = (c.t["empty"], c.t["bar"])
    pos = tree(c, vals, 270, 40, 170, 80, r=21, marks={i: (on if i in good else off) for i in range(7)})
    for i in good:
        x, y = pos[i]
        c.text(x, y, str(vals[i]), 15, white(c), path=MONO_BOLD)
    c.text(520, 200, "4", 30, c.t["accent"], path=MONO_BOLD)
    return c


def fig_lca(theme):
    c = Canvas(600, 285, theme)
    vals = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
    off = (c.t["empty"], c.t["bar"])
    marks = {i: off for i in range(len(vals))}
    marks[10] = (c.t["accent_soft"], c.t["accent"])
    marks[1] = (c.t["accent"], c.t["accent"])
    pos = tree(c, vals, 300, 34, 220, 70, r=20, marks=marks)
    x, y = pos[1]
    c.text(x, y, "5", 15, white(c), path=MONO_BOLD)
    c.text(x - 34, y - 6, "p", 15, c.t["accent"], path=MONO_BOLD)
    x, y = pos[10]
    c.text(x + 32, y - 4, "q", 15, c.t["accent"], path=MONO_BOLD)
    for a, b in ((1, 4), (4, 10)):
        (xa, ya), (xb, yb) = pos[a], pos[b]
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        c.line([(xa + ux * 20, ya + uy * 20), (xb - ux * 20, yb - uy * 20)], c.t["accent"], 4)
    return c


def fig_valid_tree(theme):
    c = Canvas(600, 250, theme)
    r = 20
    left = {0: (150, 50), 1: (70, 130), 2: (150, 130), 3: (230, 130), 4: (70, 205)}
    for a, b in [(0, 1), (0, 2), (0, 3), (1, 4)]:
        edge(c, left[a], left[b], r, c.t["accent"], 3, directed=False)
    for k, (x, y) in left.items():
        node(c, x, y, k)
    right = {0: (360, 60), 1: (450, 60), 2: (540, 60), 3: (495, 150), 4: (405, 150)}
    for a, b in [(0, 1), (1, 4)]:
        edge(c, right[a], right[b], r, c.t["text2"], 2, directed=False)
    for a, b in [(1, 2), (2, 3), (1, 3)]:
        edge(c, right[a], right[b], r, c.t["danger"], 3, directed=False)
    for k, (x, y) in right.items():
        on = k in (1, 2, 3)
        node(c, x, y, k, fill=c.t["danger_soft"] if on else None, outline=c.t["danger"] if on else None)
    verdict(c, 250, 215, True)
    verdict(c, 450, 215, False)
    c.line([(300, 30), (300, 230)], c.t["line"], 1)
    return c


def fig_flights(theme):
    c = Canvas(600, 270, theme)
    r = 22
    p = {0: (80, 135), 1: (250, 50), 2: (250, 220), 3: (500, 135)}
    best = {(0, 1), (1, 3)}
    for a, b, w in [(0, 1, 100), (1, 2, 100), (2, 0, 100), (1, 3, 600), (2, 3, 200)]:
        on = (a, b) in best
        side = 1 if (a, b) != (2, 0) else 1
        edge(c, p[a], p[b], r, c.t["accent"] if on else c.t["line"], 3 if on else 2, label=w, label_side=side)
    for k, (x, y) in p.items():
        end = k in (0, 3)
        node(c, x, y, k, r=r, fill=c.t["accent"] if end else None, text=white(c) if end else None)
    c.text(500, 190, "700", 20, c.t["accent"], path=MONO_BOLD)
    return c


def fig_jump2(theme):
    v = [2, 3, 1, 1, 4]
    c = Canvas(600, 230, theme)
    cell = 84
    x0, y = (600 - len(v) * cell) / 2, 130
    for i, k in enumerate(v):
        x = x0 + i * cell
        on = i in (0, 1, 4)
        c.rect(x + 4, y, x + cell - 4, y + cell - 8, fill=c.t["accent_soft"] if on else c.t["empty"], radius=8)
        c.text(x + cell / 2, y + (cell - 8) / 2, str(k), 22, c.t["text"], path=MONO_BOLD)
        c.text(x + cell / 2, y + cell + 8, str(i), 11, c.t["text2"], path=MONO)
    centre = lambda i: x0 + i * cell + cell / 2
    curve(c, (centre(0) + 6, y - 4), (centre(1) - 6, y - 4), 34, c.t["accent"], 3, 9)
    curve(c, (centre(1) + 6, y - 4), (centre(4) - 6, y - 4), 90, c.t["accent"], 3, 9)
    c.circle(centre(0) + 42, y - 40, 12, fill=c.t["accent"])
    c.text(centre(0) + 42, y - 40, "1", 12, white(c), path=MONO_BOLD)
    c.circle(centre(2) + 42, y - 98, 12, fill=c.t["accent"])
    c.text(centre(2) + 42, y - 98, "2", 12, white(c), path=MONO_BOLD)
    return c


def fig_partition(theme):
    s = "ababcbacadefegdehijhklij"
    parts = [(0, 9), (9, 16), (16, 24)]
    c = Canvas(600, 160, theme)
    w = 23
    x0 = (600 - len(s) * w) / 2
    cols = [c.t["accent_soft"], c.t["water_soft"], c.t["danger_soft"]]
    for k, (a, b) in enumerate(parts):
        for i in range(a, b):
            x = x0 + i * w
            c.rect(x + 1, 40, x + w - 1, 80, fill=cols[k], radius=5)
            c.text(x + w / 2, 60, s[i], 15, c.t["text"], path=MONO_BOLD)
        xa, xb = x0 + a * w + 3, x0 + b * w - 3
        c.line([(xa, 96), (xb, 96)], c.t["text2"], 2)
        c.line([(xa, 90), (xa, 102)], c.t["text2"], 2)
        c.line([(xb, 90), (xb, 102)], c.t["text2"], 2)
        c.text((xa + xb) / 2, 120, str(b - a), 17, c.t["accent"], path=MONO_BOLD)
    return c


def components(g):
    m, n = len(g), len(g[0])
    comp, k = {}, 0
    for i in range(m):
        for j in range(n):
            if g[i][j] == 1 and (i, j) not in comp:
                st = [(i, j)]
                comp[(i, j)] = k
                while st:
                    a, b = st.pop()
                    for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= x < m and 0 <= y < n and g[x][y] == 1 and (x, y) not in comp:
                            comp[(x, y)] = k
                            st.append((x, y))
                k += 1
    return comp


def fig_max_island(theme):
    g = [[0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
         [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
         [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]]
    comp = components(g)
    sizes = {}
    for k in comp.values():
        sizes[k] = sizes.get(k, 0) + 1
    big = max(sizes, key=sizes.get)
    c = Canvas(600, 330, theme)
    cell = 34
    x0, y0 = (600 - 13 * cell) / 2, 14
    fills = {p: (c.t["accent"] if k == big else c.t["water_soft"]) for p, k in comp.items()}
    grid(c, [[""] * 13 for _ in range(8)], x0, y0, cell, fills=fills)
    for p, k in comp.items():
        if k == big:
            c.text(x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2, "1", 12, white(c), path=MONO_BOLD)
    c.text(300, y0 + 8 * cell + 18, str(sizes[big]), 20, c.t["accent"], path=MONO_BOLD)
    return c


def fig_paths_obstacle(theme):
    c = Canvas(600, 260, theme)
    cell = 72
    x0, y0 = (600 - 3 * cell) / 2, 18
    vals = [[1, 1, 1], [1, "", 1], [1, 1, 2]]
    fills = {(1, 1): c.t["danger_soft"], (0, 0): c.t["accent_soft"], (2, 2): c.t["accent"]}
    grid(c, vals, x0, y0, cell, fills=fills, size=20)
    c.text(x0 + 1.5 * cell, y0 + 1.5 * cell, "✗", 28, c.t["danger"], path=FONT_BOLD)
    c.text(x0 + 2.5 * cell, y0 + 2.5 * cell, "2", 20, white(c), path=MONO_BOLD)
    return c


def fig_triangle(theme):
    t = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
    path = {(0, 0), (1, 0), (2, 1), (3, 1)}
    c = Canvas(600, 260, theme)
    w, h = 64, 52
    for i, row in enumerate(t):
        x0 = 300 - (i + 1) * w / 2
        for j, v in enumerate(row):
            x, y = x0 + j * w, 14 + i * h
            on = (i, j) in path
            c.rect(x + 4, y + 4, x + w - 4, y + h - 4, fill=c.t["accent"] if on else c.t["empty"], radius=8)
            c.text(x + w / 2, y + h / 2, str(v), 18, white(c) if on else c.t["text"], path=MONO_BOLD)
    c.text(300, 238, "2 + 3 + 5 + 1 = 11", 17, c.t["accent"], path=MONO_BOLD)
    return c


def fig_robber3(theme):
    c = Canvas(600, 240, theme)
    vals = [3, 4, 5, 1, 3, None, 1]
    on = (c.t["accent"], c.t["accent"])
    off = (c.t["empty"], c.t["bar"])
    pos = tree(c, vals, 250, 40, 170, 80, r=21, marks={i: (on if i in (1, 2) else off) for i in range(7)})
    for i in (1, 2):
        x, y = pos[i]
        c.text(x, y, str(vals[i]), 15, white(c), path=MONO_BOLD)
    c.text(500, 200, "4 + 5 = 9", 18, c.t["accent"], path=MONO_BOLD)
    return c


def fig_meeting(theme):
    c = Canvas(600, 220, theme)
    X = lambda v: 70 + v * 16
    c.circle(36, 50, 13, fill=c.t["accent"])
    c.text(36, 50, "1", 13, white(c), path=MONO_BOLD)
    c.circle(36, 110, 13, fill=c.t["water"])
    c.text(36, 110, "2", 13, white(c), path=MONO_BOLD)
    span(c, X, 0, 30, 50, c.t["accent"])
    span(c, X, 5, 10, 110, c.t["water"])
    span(c, X, 15, 20, 110, c.t["water"])
    axis(c, X, 0, 30, 165, every=5)
    return c


def fig_components(theme):
    c = Canvas(600, 220, theme)
    r = 22
    p = {0: (90, 70), 1: (200, 150), 2: (310, 70), 3: (420, 150), 4: (530, 70)}
    cols = {0: 0, 1: 0, 2: 0, 3: 1, 4: 1}
    for a, b in [(0, 1), (1, 2), (3, 4)]:
        edge(c, p[a], p[b], r, c.t["islands"][cols[a]], 3, directed=False)
    for k, (x, y) in p.items():
        col = c.t["islands"][cols[k]]
        node(c, x, y, k, r=r, fill=col, outline=col, text=white(c))
    c.text(300, 200, "2", 24, c.t["accent"], path=MONO_BOLD)
    return c


def fig_lip(theme):
    m = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
    path = [(2, 1), (2, 0), (1, 0), (0, 0)]
    c = Canvas(600, 260, theme)
    cell = 72
    x0, y0 = (600 - 3 * cell) / 2, 18
    grid(c, m, x0, y0, cell, fills={p: c.t["accent_soft"] for p in path}, size=20)
    ctr = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = ctr(a), ctr(b)
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        c.arrow(xa + dx / L * 20, ya + dy / L * 20, xb - dx / L * 20, yb - dy / L * 20, c.t["accent"], 3, 10)
    c.text(x0 + 3 * cell + 60, y0 + 1.5 * cell, "4", 28, c.t["accent"], path=MONO_BOLD)
    return c


def fig_words(theme):
    board = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
    c = Canvas(600, 270, theme)
    cell = 54
    paths = [[(0, 0), (0, 1), (1, 1), (2, 1)], [(1, 3), (1, 2), (1, 1)]]
    for k, (path, x0) in enumerate(zip(paths, (52, 332))):
        col, soft = (c.t["accent"], c.t["accent_soft"]) if k == 0 else (c.t["water"], c.t["water_soft"])
        grid(c, board, x0, 20, cell, fills={p: soft for p in path}, size=18)
        ctr = lambda p: (x0 + p[1] * cell + cell / 2, 20 + p[0] * cell + cell / 2)
        for a, b in zip(path, path[1:]):
            (xa, ya), (xb, yb) = ctr(a), ctr(b)
            dx, dy = xb - xa, yb - ya
            L = math.hypot(dx, dy)
            c.arrow(xa + dx / L * 15, ya + dy / L * 15, xb - dx / L * 15, yb - dy / L * 15, col, 3, 9)
        verdict(c, x0 + 2 * cell, 20 + 4 * cell + 18, True)
    return c


def fig_binary_path(theme):
    g = [[0, 0, 0], [1, 1, 0], [1, 1, 0]]
    path = [(0, 0), (0, 1), (1, 2), (2, 2)]
    c = Canvas(600, 260, theme)
    cell = 72
    x0, y0 = (600 - 3 * cell) / 2, 18
    fills = {(i, j): c.t["bar"] for i in range(3) for j in range(3) if g[i][j]}
    for p in path:
        fills[p] = c.t["accent_soft"]
    grid(c, g, x0, y0, cell, fills=fills, size=18)
    ctr = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = ctr(a), ctr(b)
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        c.arrow(xa + dx / L * 18, ya + dy / L * 18, xb - dx / L * 18, yb - dy / L * 18, c.t["accent"], 3, 10)
    c.text(x0 + 3 * cell + 60, y0 + 1.5 * cell, "4", 28, c.t["accent"], path=MONO_BOLD)
    return c


def fig_reverse_between(theme):
    c = Canvas(600, 170, theme)
    chain(c, [1, 2, 3, 4, 5], 60, 45, c.t["line"])
    c.arrow(300, 72, 300, 100, c.t["accent"], 3, 10)
    chain(c, [1, 4, 3, 2, 5], 60, 128, c.t["line"])
    w, gap = 58, 34
    for i in (1, 2, 3):
        for y in (45, 128):
            x = 60 + i * (w + gap)
            c.rect(x, y - 22, x + w, y + 22, outline=c.t["accent"], width=3, radius=8)
    return c



def fig_arrows(theme):
    c = Canvas(600, 250, theme)
    X = lambda v: 40 + v * 32
    rows = [((1, 6), 50), ((2, 8), 100), ((7, 12), 50), ((10, 16), 100)]
    for x in (6, 12):
        c.arrow(X(x), 170, X(x), 14, c.t["danger"], 3, 11)
        c.text(X(x), 186, str(x), 13, c.t["danger"], path=MONO_BOLD)
    for (a, b), y in rows:
        c.rect(X(a), y - 9, X(b), y + 9, fill=c.t["accent_soft"], outline=c.t["accent"], width=2, radius=9)
        for v in (a, b):
            c.rect(X(v) - 10, y - 27, X(v) + 10, y - 13, fill=c.t["bg"], radius=4)
            c.text(X(v), y - 20, str(v), 11, c.t["text2"], path=MONO)
    axis(c, X, 0, 17, 210)
    return c


def fig_falling(theme):
    m = [[2, 1, 3], [6, 5, 4], [7, 8, 9]]
    path = [(0, 1), (1, 1), (2, 0)]
    c = Canvas(600, 260, theme)
    cell = 72
    x0, y0 = (600 - 3 * cell) / 2, 18
    grid(c, m, x0, y0, cell, fills={p: c.t["accent_soft"] for p in path}, size=20)
    ctr = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = ctr(a), ctr(b)
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        c.arrow(xa + dx / L * 20, ya + dy / L * 20, xb - dx / L * 20, yb - dy / L * 20, c.t["accent"], 3, 10)
    c.text(x0 + 3 * cell + 72, y0 + 1.5 * cell, "1 + 5 + 7", 15, c.t["text2"], path=MONO_BOLD)
    c.text(x0 + 3 * cell + 72, y0 + 1.5 * cell + 28, "= 13", 20, c.t["accent"], path=MONO_BOLD)
    return c


def fig_staircase(theme):
    m = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
    path = [(0, 4), (0, 3), (0, 2), (0, 1), (1, 1)]
    c = Canvas(600, 300, theme)
    cell = 54
    x0, y0 = (600 - 5 * cell) / 2, 14
    fills = {p: c.t["accent_soft"] for p in path}
    fills[(1, 1)] = c.t["accent"]
    grid(c, m, x0, y0, cell, fills=fills, size=16)
    c.text(x0 + 1.5 * cell, y0 + 1.5 * cell, "5", 16, white(c), path=MONO_BOLD)
    ctr = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = ctr(a), ctr(b)
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        c.arrow(xa + dx / L * 15, ya + dy / L * 15, xb - dx / L * 26, yb - dy / L * 26, c.t["accent"], 3, 9)
    return c


def fig_safe_states(theme):
    c = Canvas(600, 260, theme)
    r = 21
    pos = {0: (80, 60), 1: (240, 60), 3: (160, 190), 2: (330, 190), 4: (480, 60), 5: (480, 190), 6: (560, 125)}
    graph = [[1, 2], [2, 3], [5], [0], [5], [], []]
    safe = {2, 4, 5, 6}
    for u, vs in enumerate(graph):
        for v in vs:
            bad = u not in safe and v not in safe
            edge(c, pos[u], pos[v], r, c.t["danger"] if bad else c.t["text2"], 3 if bad else 2)
    for k, (x, y) in pos.items():
        if k in safe:
            node(c, x, y, k, r=r, fill=c.t["success"], outline=c.t["success"], text=white(c))
        else:
            node(c, x, y, k, r=r, fill=c.t["danger_soft"], outline=c.t["danger"])
    return c


def fig_remainders(theme):
    c = Canvas(600, 230, theme)
    nums = [23, 2, 4, 6, 7]
    w = 76
    x0 = (600 - 5 * w) / 2
    cells(c, nums, x0, 30, w, fills={1: c.t["accent"], 2: c.t["accent"]}, colors={1: white(c), 2: white(c)}, size=20, h=52)
    pre = [0, 5, 1, 5, 5, 0]
    for i, v in enumerate(pre):
        x = x0 + i * w
        on = i in (1, 3)
        c.circle(x, 140, 17, fill=c.t["accent_soft"] if on else c.t["empty"], outline=c.t["accent"] if on else c.t["line"], width=2)
        c.text(x, 140, str(v), 15, c.t["text"], path=MONO_BOLD)
        c.line([(x, 88), (x, 120)], c.t["line"], 1)
    curve(c, (x0 + w + 6, 162), (x0 + 3 * w - 6, 162), -36, c.t["accent"], 3, 9)
    c.text(x0 + 2 * w, 212, "2 + 4 = 6", 15, c.t["accent"], path=MONO_BOLD)
    return c


def fig_points_line(theme):
    c = Canvas(600, 300, theme)
    X = lambda v: 200 + v * 44
    Y = lambda v: 260 - v * 44
    for v in range(0, 6):
        c.line([(X(v), Y(0)), (X(v), Y(5))], c.t["empty"], 1)
        c.line([(X(0), Y(v)), (X(5), Y(v))], c.t["empty"], 1)
        c.text(X(v), Y(0) + 16, str(v), 11, c.t["text2"], path=MONO)
        if v:
            c.text(X(0) - 14, Y(v), str(v), 11, c.t["text2"], path=MONO)
    c.line([(X(0), Y(0)), (X(5.4), Y(0))], c.t["line"], 2)
    c.line([(X(0), Y(0)), (X(0), Y(5.4))], c.t["line"], 2)
    c.line([(X(0.2), Y(4.8)), (X(4.8), Y(0.2))], c.t["accent"], 3)
    pts = [(1, 1), (3, 2), (5, 3), (4, 1), (2, 3), (1, 4)]
    for x, y in pts:
        on = x + y == 5
        c.circle(X(x), Y(y), 9, fill=c.t["accent"] if on else c.t["bar"], outline=c.t["bg"], width=2)
    c.text(X(4.9), Y(1.1) - 4, "x + y = 5", 14, c.t["accent"], anchor="lm", path=MONO_BOLD)
    return c


def fig_perm_blocks(theme):
    c = Canvas(600, 230, theme)
    perms = ["1 2 3", "1 3 2", "2 1 3", "2 3 1", "3 1 2", "3 2 1"]
    bw, gap = 84, 6
    x0 = (600 - 6 * bw - 5 * gap - 2 * 18) / 2
    xs = []
    for i, ptxt in enumerate(perms):
        x = x0 + i * (bw + gap) + (i // 2) * 18
        xs.append(x)
        on = i == 2
        c.rect(x, 90, x + bw, 136, fill=c.t["accent"] if on else c.t["empty"], radius=8)
        c.text(x + bw / 2, 113, ptxt, 16, white(c) if on else c.t["text"], path=MONO_BOLD)
        c.text(x + bw / 2, 152, str(i + 1), 11, c.t["text2"], path=MONO)
    for b in range(3):
        a, e = xs[2 * b], xs[2 * b + 1] + bw
        c.line([(a, 70), (a, 62), (e, 62), (e, 70)], c.t["line"], 2)
        c.text((a + e) / 2, 42, f"{b + 1} …", 15, c.t["text2"], path=MONO_BOLD)
    c.text(300, 196, "k = 3", 16, c.t["accent"], path=MONO_BOLD)
    return c


def fig_shortest_k(theme):
    c = Canvas(600, 210, theme)
    nums = [2, -1, 2]
    w = 80
    x0 = (600 - 3 * w) / 2
    cells(c, nums, x0, 30, w, fills={i: c.t["accent_soft"] for i in range(3)}, size=20, h=52)
    pre = [0, 2, 1, 3]
    for i, v in enumerate(pre):
        x = x0 + i * w
        on = i in (0, 3)
        c.circle(x, 132, 17, fill=c.t["accent"] if on else c.t["empty"], outline=c.t["accent"] if on else c.t["line"], width=2)
        c.text(x, 132, str(v), 15, white(c) if on else c.t["text"], path=MONO_BOLD)
        c.line([(x, 88), (x, 113)], c.t["line"], 1)
    c.text(300, 186, "3 − 0 = 3 ≥ k", 15, c.t["accent"], path=MONO_BOLD)
    return c


def fig_trim(theme):
    c = Canvas(600, 300, theme)
    off = (c.t["danger_soft"], c.t["danger"])
    before = [3, 0, 4, None, 2, None, None, None, None, 1]
    pos = tree(c, before, 150, 40, 110, 72, r=19, marks={1: off, 2: off})
    for i in (1, 2):
        x, y = pos[i]
        c.line([(x - 13, y - 13), (x + 13, y + 13)], c.t["danger"], 3)
    after = [3, 2, None, 1]
    tree(c, after, 450, 40, 110, 72, r=19)
    c.arrow(285, 130, 330, 130, c.t["accent"], 3, 10)
    c.text(300, 280, "[1, 3]", 16, c.t["accent"], path=MONO_BOLD)
    return c


def fig_lis_k(theme):
    c = Canvas(600, 220, theme)
    nums = [4, 2, 1, 4, 3, 4, 5, 8, 15]
    pick = [2, 4, 5, 6, 7]
    w = 58
    x0 = (600 - 9 * w) / 2
    fills = {i: c.t["accent"] for i in pick}
    fills[8] = c.t["danger_soft"]
    cells(c, nums, x0, 100, w, fills=fills, colors={i: white(c) for i in pick}, size=18, h=48)
    for a, b in zip(pick, pick[1:]):
        xa, xb = x0 + a * w + w / 2, x0 + b * w + w / 2
        curve(c, (xa + 4, 96), (xb - 4, 96), 22 + (b - a) * 8, c.t["accent"], 2, 8)
        c.text((xa + xb) / 2, 96 - 22 - (b - a) * 8 - 2, f"+{nums[b] - nums[a]}", 12, c.t["accent"], path=MONO_BOLD)
    x7, x8 = x0 + 7 * w + w / 2, x0 + 8 * w + w / 2
    dashed(c, (x7 + 4, 160), (x8 - 4, 160), c.t["danger"], 2, 7)
    c.text((x7 + x8) / 2, 178, "+7", 12, c.t["danger"], path=MONO_BOLD)
    c.text(300, 205, "k = 3", 15, c.t["text2"], path=MONO_BOLD)
    return c


def fig_xor_bits(theme):
    c = Canvas(600, 220, theme)
    rows = [("5", "00101"), ("25", "11001"), ("28", "11100")]
    w = 46
    x0 = 220
    for r, (dec, bits) in enumerate(rows):
        y = 30 + r * 60
        if r == 2:
            c.line([(x0 - 70, y - 10), (x0 + 5 * w + 10, y - 10)], c.t["line"], 2)
        c.text(x0 - 40, y + 20, dec, 18, c.t["accent"] if r == 2 else c.t["text"], path=MONO_BOLD)
        for i, b in enumerate(bits):
            x = x0 + i * w
            on = r == 2 and b == "1"
            c.rect(x + 3, y, x + w - 3, y + 40, fill=c.t["accent"] if on else (c.t["accent_soft"] if b == "1" else c.t["empty"]), radius=7)
            c.text(x + w / 2, y + 20, b, 18, white(c) if on else c.t["text"], path=MONO_BOLD)
    c.text(x0 - 85, 110, "⊕", 22, c.t["text2"], path=FONT_BOLD)
    return c


def fig_digits(theme):
    c = Canvas(600, 230, theme)
    opts = [["0", "2", "4", "6", "8"], ["2", "3", "5", "7"]] * 2
    w = 96
    x0 = (600 - 4 * w - 3 * 30) / 2
    for i, o in enumerate(opts):
        x = x0 + i * (w + 30)
        c.text(x + w / 2, 18, str(i), 12, c.t["text2"], path=MONO)
        for j, d in enumerate(o):
            y = 34 + j * 28
            c.rect(x + 18, y, x + w - 18, y + 24, fill=c.t["accent_soft"] if i % 2 == 0 else c.t["water_soft"], radius=6)
            c.text(x + w / 2, y + 12, d, 14, c.t["text"], path=MONO_BOLD)
        if i < 3:
            c.text(x + w + 15, 104, "×", 20, c.t["text2"], path=FONT_BOLD)
    c.text(300, 208, "5 · 4 · 5 · 4 = 400", 16, c.t["accent"], path=MONO_BOLD)
    return c


def fig_queries(theme):
    c = Canvas(600, 260, theme)
    X = lambda v: 60 + v * 66
    rows = [((1, 4), 40), ((2, 4), 76), ((3, 6), 112), ((4, 4), 148)]
    for q in (2, 3, 4, 5):
        dashed(c, (X(q), 22), (X(q), 176), c.t["text2"], 1, 6)
    for (a, b), y in rows:
        if a == b:
            c.circle(X(a), y, 9, fill=c.t["accent"])
        else:
            c.rect(X(a), y - 9, X(b), y + 9, fill=c.t["accent_soft"], outline=c.t["accent"], width=2, radius=9)
        c.text(X(b) + 26, y, str(b - a + 1), 13, c.t["accent"], path=MONO_BOLD)
    axis(c, X, 0, 7, 196)
    for q, ans in ((2, 3), (3, 3), (4, 1), (5, 4)):
        c.rect(X(q) - 15, 222, X(q) + 15, 248, fill=c.t["accent"], radius=7)
        c.text(X(q), 235, str(ans), 14, white(c), path=MONO_BOLD)
    return c


def fig_effort(theme):
    m = [[1, 2, 2], [3, 8, 2], [5, 3, 5]]
    path = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
    c = Canvas(600, 260, theme)
    cell = 72
    x0, y0 = (600 - 3 * cell) / 2 - 60, 18
    fills = {p: c.t["accent_soft"] for p in path}
    fills[(1, 1)] = c.t["bar"]
    grid(c, m, x0, y0, cell, fills=fills, size=20)
    ctr = lambda p: (x0 + p[1] * cell + cell / 2, y0 + p[0] * cell + cell / 2)
    for a, b in zip(path, path[1:]):
        (xa, ya), (xb, yb) = ctr(a), ctr(b)
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy)
        c.arrow(xa + dx / L * 18, ya + dy / L * 18, xb - dx / L * 20, yb - dy / L * 20, c.t["accent"], 3, 9)
    tx = x0 + 3 * cell + 90
    c.text(tx, y0 + cell * 1.2, "2, 2, 2, 2", 15, c.t["text2"], path=MONO_BOLD)
    c.text(tx, y0 + cell * 1.2 + 30, "max = 2", 18, c.t["accent"], path=MONO_BOLD)
    return c


def fig_root_trie(theme):
    c = Canvas(600, 270, theme)
    r = 17
    pos = {"": (200, 30), "c": (110, 100), "b": (200, 100), "r": (290, 100), "ca": (110, 165), "ba": (200, 165),
           "ra": (290, 165), "cat": (110, 230), "bat": (200, 230), "rat": (290, 230)}
    for k, (x, y) in pos.items():
        if k:
            px, py = pos[k[:-1]]
            edge(c, (px, py), (x, y), r, c.t["line"], 2, directed=False)
    for k, (x, y) in pos.items():
        end = len(k) == 3
        on = k in ("c", "ca", "cat")
        fill = c.t["accent"] if end else (c.t["accent_soft"] if on else c.t["empty"])
        c.circle(x, y, r, fill=fill, outline=c.t["accent"] if (on or end) else c.t["line"], width=2)
        c.text(x, y, k[-1] if k else "·", 15, white(c) if end else c.t["text"], path=MONO_BOLD)
    c.text(450, 110, "cattle", 18, c.t["text2"], path=MONO_BOLD)
    c.arrow(450, 130, 450, 165, c.t["accent"], 3, 10)
    c.text(450, 188, "cat", 20, c.t["accent"], path=MONO_BOLD)
    return c


def fig_semesters(theme):
    c = Canvas(600, 220, theme)
    r = 22
    cols = [190 - 90, 300, 410 + 90]
    pos = {2: (cols[0], 70), 3: (cols[0], 150), 1: (cols[1], 110), 4: (cols[2], 110)}
    for x in cols:
        c.rect(x - 52, 22, x + 52, 198, fill=c.t["empty"], radius=14)
    for i, x in enumerate(cols):
        c.text(x, 186, str(i + 1), 13, c.t["text2"], path=MONO_BOLD)
    for a, b in [(2, 1), (3, 1), (1, 4)]:
        edge(c, pos[a], pos[b], r, c.t["accent"], 3)
    for k, (x, y) in pos.items():
        node(c, x, y, k, r=r)
    return c


def fig_jump6(theme):
    c = Canvas(600, 210, theme)
    nums = [1, -1, -2, 4, -7, 3]
    path = [0, 1, 3, 5]
    w = 80
    x0 = (600 - 6 * w) / 2
    fills = {i: c.t["accent"] for i in path}
    cells(c, nums, x0, 110, w, fills=fills, colors={i: white(c) for i in path}, size=20, h=50, idx=True)
    for a, b in zip(path, path[1:]):
        curve(c, (x0 + a * w + w / 2 + 4, 104), (x0 + b * w + w / 2 - 4, 104), 26 + (b - a) * 14, c.t["accent"], 3, 9)
    c.text(300, 26, "1 − 1 + 4 + 3 = 7", 15, c.t["accent"], path=MONO_BOLD)
    return c


def links(c, values, x0, y, fills=None, colors=None, w=52, gap=26, end=True, cross=()):
    """A linked list of boxes with arrows; returns each box's centre x."""
    xs = []
    for i, v in enumerate(values):
        x = x0 + i * (w + gap)
        xs.append(x + w / 2)
        fill = (fills or {}).get(i, c.t["accent_soft"])
        c.rect(x, y - 20, x + w, y + 20, fill=fill, outline=c.t["accent"] if fill == c.t["accent_soft"] else fill, width=2, radius=8)
        c.text(x + w / 2, y, str(v), 16, (colors or {}).get(i, c.t["text"]), path=MONO_BOLD)
        if i in cross:
            c.line([(x + 6, y - 14), (x + w - 6, y + 14)], c.t["danger"], 3)
        if i < len(values) - 1 or end:
            c.arrow(x + w + 3, y, x + w + gap - 3, y, c.t["text2"], 2, 7)
    if end:
        c.text(x0 + len(values) * (w + gap) + 6, y, "∅", 16, c.t["text2"])
    return xs


def list_width(n, w=52, gap=26):
    return n * (w + gap) + 14


def fig_merge_lists(theme):
    c = Canvas(600, 250, theme)
    a, b = c.t["accent"], c.t["water"]
    x0 = (600 - list_width(3)) / 2
    links(c, [1, 2, 4], x0, 34, fills={i: a for i in range(3)}, colors={i: white(c) for i in range(3)})
    links(c, [1, 3, 4], x0, 94, fills={i: b for i in range(3)}, colors={i: white(c) for i in range(3)})
    c.arrow(300, 124, 300, 160, c.t["text2"], 3, 10)
    src = [a, b, a, b, a, b]
    x0 = (600 - list_width(6)) / 2
    links(c, [1, 1, 2, 3, 4, 4], x0, 200, fills=dict(enumerate(src)), colors={i: white(c) for i in range(6)})
    return c


def fig_depth(theme):
    c = Canvas(600, 230, theme)
    on = (c.t["accent"], c.t["accent"])
    pos = tree(c, [3, 9, 20, None, None, 15, 7], 320, 40, 150, 72, r=20, marks={0: on, 2: on, 5: on})
    for i in (0, 2, 5):
        x, y = pos[i]
        c.text(x, y, str([3, 9, 20, None, None, 15, 7][i]), 15, white(c), path=MONO_BOLD)
    for d in range(3):
        c.text(70, 40 + d * 72, str(d + 1), 15, c.t["text2"], path=MONO_BOLD)
    return c


def stock_bars(c, prices, colors, unit=26):
    bw, gap = 50, 22
    x0 = (600 - len(prices) * (bw + gap) + gap) / 2
    base = 225
    xs = bars(c, prices, x0, base, unit, bw, gap, colors=colors, labels=False)
    for i, (x, v) in enumerate(zip(xs, prices)):
        c.text(x + bw / 2, base - v * unit - 14, str(v), 13, c.t["text"], path=MONO_BOLD)
        c.text(x + bw / 2, base + 16, str(i + 1), 11, c.t["text2"], path=MONO)
    return xs, bw, unit, base


def fig_stock(theme):
    c = Canvas(600, 260, theme)
    xs, bw, unit, base = stock_bars(c, [7, 1, 5, 3, 6, 4], {1: c.t["success"], 4: c.t["accent"]}, unit=22)
    a = (xs[1] + bw / 2, base - 1 * unit - 28)
    b = (xs[4] + bw / 2 - 4, base - 6 * unit - 26)
    curve(c, a, b, 70, c.t["accent"], 3, 10)
    c.text((a[0] + b[0]) / 2 + 30, 26, "+5", 18, c.t["accent"], path=MONO_BOLD)
    return c


def fig_stock2(theme):
    c = Canvas(600, 260, theme)
    xs, bw, unit, base = stock_bars(c, [7, 1, 5, 3, 6, 4], {1: c.t["success"], 2: c.t["accent"], 3: c.t["success"], 4: c.t["accent"]})
    for (i, j, gain) in ((1, 2, 4), (3, 4, 3)):
        a = (xs[i] + bw / 2, base - [7, 1, 5, 3, 6, 4][i] * unit - 30)
        b = (xs[j] + bw / 2, base - [7, 1, 5, 3, 6, 4][j] * unit - 30)
        c.arrow(a[0] + 6, a[1], b[0] - 10, b[1] + 14, c.t["accent"], 3, 9)
        c.text((a[0] + b[0]) / 2 - 12, (a[1] + b[1]) / 2 - 10, f"+{gain}", 15, c.t["accent"], path=MONO_BOLD)
    c.text(520, 40, "= 7", 18, c.t["accent"], path=MONO_BOLD)
    return c


def fig_bsearch(theme):
    c = Canvas(600, 240, theme)
    nums = [-1, 0, 3, 5, 9, 12]
    w = 70
    x0 = (600 - 6 * w) / 2
    for row, (lo, mid, hi, y) in enumerate(((0, 2, 5, 36), (3, 4, 5, 136))):
        fills = {i: (c.t["accent_soft"] if lo <= i <= hi else c.t["empty"]) for i in range(6)}
        fills[mid] = c.t["accent"] if row == 0 else c.t["success"]
        colors = {mid: white(c)}
        for i in range(6):
            if not lo <= i <= hi:
                colors[i] = c.t["text2"]
        cells(c, nums, x0, y, w, fills=fills, colors=colors, size=18, h=48)
        for i, name in ((lo, "lo"), (mid, "mid"), (hi, "hi")):
            c.text(x0 + i * w + w / 2 + (8 if name == "hi" and hi == mid else 0), y + 64, name, 12, c.t["text2"], path=MONO_BOLD)
    c.text(x0 + 6 * w + 30, 60, "3 < 9", 13, c.t["text2"], path=MONO_BOLD)
    c.text(x0 + 6 * w + 30, 160, "9 ✓", 15, c.t["success"], path=MONO_BOLD)
    return c


def fig_move_zeroes(theme):
    c = Canvas(600, 210, theme)
    w = 70
    x0 = (600 - 5 * w) / 2
    before, after = [0, 1, 0, 3, 12], [1, 3, 12, 0, 0]
    z = c.t["empty"]
    cells(c, before, x0, 24, w, fills={i: (z if v == 0 else c.t["accent"]) for i, v in enumerate(before)},
          colors={i: (c.t["text2"] if v == 0 else white(c)) for i, v in enumerate(before)}, size=18, h=46)
    cells(c, after, x0, 140, w, fills={i: (z if v == 0 else c.t["accent"]) for i, v in enumerate(after)},
          colors={i: (c.t["text2"] if v == 0 else white(c)) for i, v in enumerate(after)}, size=18, h=46)
    for a, b in ((1, 0), (3, 1), (4, 2)):
        c.arrow(x0 + a * w + w / 2, 76, x0 + b * w + w / 2, 134, c.t["accent"], 2, 8)
    return c


def fig_same_tree(theme):
    c = Canvas(600, 200, theme)
    tree(c, [1, 2], 170, 50, 80, 80, r=20)
    tree(c, [1, None, 2], 430, 50, 80, 80, r=20)
    c.text(300, 90, "≠", 30, c.t["danger"], path=FONT_BOLD)
    c.text(170, 180, "p", 15, c.t["text2"], path=MONO_BOLD)
    c.text(430, 180, "q", 15, c.t["text2"], path=MONO_BOLD)
    return c


def fig_pal_list(theme):
    c = Canvas(600, 170, theme)
    x0 = (600 - list_width(4, 64, 40)) / 2
    xs = links(c, [1, 2, 2, 1], x0, 110, w=64, gap=40)
    curve(c, (xs[0], 86), (xs[3], 86), 100, c.t["accent"], 2, 0)
    curve(c, (xs[1], 86), (xs[2], 86), 40, c.t["accent"], 2, 0)
    c.text(300, 30, "=", 18, c.t["accent"], path=MONO_BOLD)
    c.text(300, 60, "=", 18, c.t["accent"], path=MONO_BOLD)
    return c


def fig_merge_sorted(theme):
    c = Canvas(600, 240, theme)
    w = 64
    x0 = (600 - 6 * w) / 2
    a, b = c.t["accent"], c.t["water"]
    cells(c, [1, 2, 3, "·", "·", "·"], x0, 20, w, fills={0: a, 1: a, 2: a}, colors={0: white(c), 1: white(c), 2: white(c), 3: c.t["text2"], 4: c.t["text2"], 5: c.t["text2"]}, size=18, h=44)
    cells(c, [2, 5, 6], x0 + 3 * w, 80, w, fills={0: b, 1: b, 2: b}, colors={i: white(c) for i in range(3)}, size=18, h=44)
    c.arrow(300, 136, 300, 160, c.t["text2"], 3, 9)
    res = [1, 2, 2, 3, 5, 6]
    src = [a, a, b, a, b, b]
    cells(c, res, x0, 170, w, fills=dict(enumerate(src)), colors={i: white(c) for i in range(6)}, size=18, h=44)
    return c


def fig_closest(theme):
    c = Canvas(600, 280, theme)
    U = 46
    X = lambda v: 300 + v * U
    Y = lambda v: 200 - v * U
    c.line([(X(-3.5), Y(0)), (X(3.5), Y(0))], c.t["line"], 2)
    c.line([(X(0), Y(-1.4)), (X(0), Y(3.8))], c.t["line"], 2)
    for v in range(-3, 4):
        if v:
            c.text(X(v), Y(0) + 15, str(v), 11, c.t["text2"], path=MONO)
    for v in range(1, 4):
        c.text(X(0) - 13, Y(v), str(v), 11, c.t["text2"], path=MONO)
    r8, r10 = math.sqrt(8) * U, math.sqrt(10) * U
    for r, col, wd in ((r8, c.t["accent"], 2), (r10, c.t["line"], 1)):
        c.d.arc([(X(0) - r) * S, (Y(0) - r) * S, (X(0) + r) * S, (Y(0) + r) * S], 180, 360, fill=col, width=wd * S)
    c.line([(X(0), Y(0)), (X(-2), Y(2))], c.t["accent"], 2)
    c.line([(X(0), Y(0)), (X(1), Y(3))], c.t["text2"], 2)
    c.circle(X(-2), Y(2), 8, fill=c.t["accent"])
    c.circle(X(1), Y(3), 8, fill=c.t["bar"])
    c.circle(X(0), Y(0), 5, fill=c.t["text"])
    c.text(X(-2) - 26, Y(2) - 14, "√8", 14, c.t["accent"], path=MONO_BOLD)
    c.text(X(1) + 30, Y(3) + 2, "√10", 14, c.t["text2"], path=MONO_BOLD)
    return c


def fig_next_perm(theme):
    c = Canvas(600, 230, theme)
    w = 70
    x0 = (600 - 5 * w) / 2
    before = [1, 3, 5, 4, 2]
    cells(c, before, x0, 24, w, fills={1: c.t["accent"], 3: c.t["orange"], 2: c.t["accent_soft"], 4: c.t["accent_soft"]},
          colors={1: white(c), 3: white(c)}, size=18, h=46)
    curve(c, (x0 + 1.5 * w, 20), (x0 + 3.5 * w, 20), 20, c.t["orange"], 2, 8)
    after = [1, 4, 2, 3, 5]
    cells(c, after, x0, 150, w, fills={1: c.t["orange"], 2: c.t["accent_soft"], 3: c.t["accent_soft"], 4: c.t["accent_soft"]},
          colors={1: white(c)}, size=18, h=46)
    c.arrow(300, 84, 300, 140, c.t["text2"], 3, 10)
    c.text(x0 + 3.5 * w, 213, "↺", 18, c.t["accent"], path=FONT_BOLD)
    return c


def fig_zigzag(theme):
    c = Canvas(600, 230, theme)
    pos = tree(c, [3, 9, 20, None, None, 15, 7], 300, 40, 150, 72, r=20)
    # One arrow per level, to the right of the tree: the reading direction alternates.
    for y, right in ((40, True), (112, False), (184, True)):
        a, b = (500, 560) if right else (560, 500)
        c.arrow(a, y, b, y, c.t["accent"], 3, 10)
    return c


def fig_circular(theme):
    c = Canvas(600, 190, theme)
    w = 90
    x0 = (600 - 3 * w) / 2
    cells(c, [1, 2, 1], x0, 70, w, fills={1: c.t["accent"]}, colors={1: white(c)}, size=20, h=54, idx=True)
    curve(c, (x0 + w / 2 + 6, 64), (x0 + 1.5 * w - 6, 64), 26, c.t["accent"], 2, 8)
    # the last element wraps around under the row to the start
    xl, xf = x0 + 2.5 * w, x0 + 0.5 * w
    c.line([(xl, 150), (xl, 172), (xf - 30, 172), (xf - 30, 97)], c.t["text2"], 2)
    c.arrow(xf - 30, 97, x0 - 2, 97, c.t["text2"], 2, 8)
    c.text(x0 + 0.5 * w, 30, "2", 15, c.t["accent"], path=MONO_BOLD)
    c.text(x0 + 1.5 * w, 30, "-1", 15, c.t["text2"], path=MONO_BOLD)
    c.text(x0 + 2.5 * w, 30, "2", 15, c.t["accent"], path=MONO_BOLD)
    return c


def fig_kth_matrix(theme):
    m = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    order = {(0, 0): 1, (0, 1): 2, (0, 2): 3, (1, 0): 4, (1, 1): 5, (2, 0): 6, (1, 2): 7, (2, 1): 8, (2, 2): 9}
    c = Canvas(600, 250, theme)
    cell = 70
    x0, y0 = (600 - 3 * cell) / 2, 18
    fills = {p: (c.t["accent_soft"] if o < 8 else c.t["empty"]) for p, o in order.items()}
    fills[(2, 1)] = c.t["accent"]
    grid(c, m, x0, y0, cell, fills=fills, size=20)
    c.text(x0 + 1.5 * cell, y0 + 2.5 * cell, "13", 20, white(c), path=MONO_BOLD)
    for (i, j), o in order.items():
        c.text(x0 + j * cell + cell - 12, y0 + i * cell + 14, str(o), 10, white(c) if (i, j) == (2, 1) else c.t["text2"], path=MONO)
    c.text(x0 + 3 * cell + 70, y0 + 1.5 * cell, "k = 8", 16, c.t["accent"], path=MONO_BOLD)
    return c


def list_pair(c, before, after, fills_b=None, fills_a=None, cross=(), w=52, gap=26):
    xb = (600 - list_width(len(before), w, gap)) / 2
    xa = (600 - list_width(len(after), w, gap)) / 2
    wh = lambda f: {i: white(c) for i, col in (f or {}).items() if col != c.t["accent_soft"]}
    links(c, before, xb, 40, fills=fills_b, colors=wh(fills_b), w=w, gap=gap, cross=cross)
    c.arrow(300, 72, 300, 104, c.t["text2"], 3, 10)
    links(c, after, xa, 136, fills=fills_a, colors=wh(fills_a), w=w, gap=gap)


def fig_dedup(theme):
    c = Canvas(600, 170, theme)
    list_pair(c, [1, 1, 2], [1, 2], fills_b={1: c.t["danger_soft"]}, cross=(1,), w=64, gap=40)
    return c


def fig_odd_even(theme):
    c = Canvas(600, 170, theme)
    a, b = c.t["accent"], c.t["water"]
    list_pair(c, [1, 2, 3, 4, 5], [1, 3, 5, 2, 4], fills_b={0: a, 1: b, 2: a, 3: b, 4: a}, fills_a={0: a, 1: a, 2: a, 3: b, 4: b})
    return c


def fig_swap_pairs(theme):
    c = Canvas(600, 170, theme)
    a, b = c.t["accent"], c.t["water"]
    list_pair(c, [1, 2, 3, 4], [2, 1, 4, 3], fills_b={0: a, 1: a, 2: b, 3: b}, fills_a={0: a, 1: a, 2: b, 3: b}, w=60, gap=34)
    return c


def fig_rotate_list(theme):
    c = Canvas(600, 170, theme)
    o = c.t["orange"]
    list_pair(c, [1, 2, 3, 4, 5], [4, 5, 1, 2, 3], fills_b={3: o, 4: o}, fills_a={0: o, 1: o})
    return c


def fig_sort_list(theme):
    c = Canvas(600, 170, theme)
    list_pair(c, [4, 2, 1, 3], [1, 2, 3, 4], w=60, gap=34)
    return c


def fig_partition_list(theme):
    c = Canvas(600, 170, theme)
    a = c.t["accent"]
    list_pair(c, [1, 4, 3, 2, 5, 2], [1, 2, 2, 4, 3, 5], fills_b={0: a, 3: a, 5: a}, fills_a={0: a, 1: a, 2: a}, w=46, gap=24)
    return c


def fig_car_pool(theme):
    c = Canvas(600, 260, theme)
    X = lambda v: 60 + v * 62
    c.rect(X(1), 40 - 11, X(5), 40 + 11, fill=c.t["accent_soft"], outline=c.t["accent"], width=2, radius=11)
    c.text((X(1) + X(5)) / 2, 40, "2", 14, c.t["text"], path=MONO_BOLD)
    c.rect(X(3), 76 - 11, X(7), 76 + 11, fill=c.t["water_soft"], outline=c.t["water"], width=2, radius=11)
    c.text((X(3) + X(7)) / 2, 76, "3", 14, c.t["text"], path=MONO_BOLD)
    # passengers in the car along the road, as bars per segment
    base, unit = 196, 16
    load = {1: 2, 2: 2, 3: 5, 4: 5, 5: 3, 6: 3}
    for x0, v in load.items():
        over = v > 4
        c.rect(X(x0) + 2, base - v * unit, X(x0 + 1) - 2, base, fill=c.t["danger"] if over else c.t["bar"], radius=3)
        c.text((X(x0) + X(x0 + 1)) / 2, base - v * unit / 2, str(v), 13, white(c) if over else c.t["text"], path=MONO_BOLD)
    dashed(c, (X(0), base - 4 * unit), (X(8), base - 4 * unit), c.t["accent"], 2, 8)
    c.text(X(8) + 22, base - 4 * unit, "4", 14, c.t["accent"], path=MONO_BOLD)
    axis(c, X, 0, 8, base + 6)
    return c


def fig_stick(theme):
    c = Canvas(600, 200, theme)
    X = lambda v: 70 + v * 66
    y = 70
    c.rect(X(0), y - 12, X(7), y + 12, fill=c.t["orange"], radius=6)
    order = {3: (1, 7), 5: (2, 4), 1: (3, 3), 4: (4, 2)}
    for x, (k, cost) in order.items():
        c.line([(X(x), y - 22), (X(x), y + 22)], c.t["text"], 3)
        c.circle(X(x), y - 38, 12, fill=c.t["accent"])
        c.text(X(x), y - 38, str(k), 13, white(c), path=MONO_BOLD)
        c.text(X(x), y + 40, f"+{cost}", 13, c.t["accent"], path=MONO_BOLD)
    for v in range(8):
        c.text(X(v), y + 66, str(v), 11, c.t["text2"], path=MONO)
    c.text(300, 176, "7 + 4 + 3 + 2 = 16", 16, c.t["accent"], path=MONO_BOLD)
    return c


def fig_buses(theme):
    c = Canvas(600, 230, theme)
    r = 20
    a, b = c.t["accent"], c.t["water"]
    p = {1: (90, 70), 2: (210, 70), 7: (330, 120), 3: (450, 70), 6: (520, 175)}
    c.line([p[1], p[2], p[7], p[1]], a, 6)
    c.line([p[3], p[6], p[7], p[3]], b, 6)
    for k, (x, y) in p.items():
        shared = k == 7
        col = a if k in (1, 2) else b
        c.circle(x, y, r, fill=c.t["bg"], outline=c.t["text"] if shared else col, width=3)
        c.text(x, y, str(k), 15, c.t["text"], path=MONO_BOLD)
    for k, s in ((1, "S"), (6, "T")):
        x, y = p[k]
        c.text(x, y + 36, s, 14, c.t["text2"], path=MONO_BOLD)
    c.rect(150, 190, 174, 204, fill=a, radius=4)
    c.text(186, 197, "0", 13, c.t["text2"], anchor="lm", path=MONO_BOLD)
    c.rect(230, 190, 254, 204, fill=b, radius=4)
    c.text(266, 197, "1", 13, c.t["text2"], anchor="lm", path=MONO_BOLD)
    return c


def fig_pivot(theme):
    c = Canvas(600, 190, theme)
    nums, p, w = [1, 7, 3, 6, 5, 6], 3, 76
    x0 = (600 - len(nums) * w) / 2
    fills = {i: c.t["water_soft"] for i in range(len(nums))}
    fills[p] = c.t["accent"]
    cells(c, [v if i != p else "" for i, v in enumerate(nums)], x0, 40, w, fills=fills, size=20, h=52)
    c.text(x0 + (p + 0.5) * w, 66, str(nums[p]), 20, white(c), path=MONO_BOLD)
    for i in range(len(nums)):
        c.text(x0 + (i + 0.5) * w, 24, str(i), 11, c.t["text2"], path=MONO)
    for a, b, s in ((0, p, "1 + 7 + 3 = 11"), (p + 1, len(nums), "5 + 6 = 11")):
        l, r = x0 + a * w + 6, x0 + b * w - 6
        c.line([(l, 108), (l, 118), (r, 118), (r, 108)], c.t["water"], 2)
        c.text((l + r) / 2, 142, s, 15, c.t["text"], path=MONO_BOLD)
    return c


def fig_ones(theme):
    c = Canvas(600, 170, theme)
    nums, flip, win, w = [1, 1, 0, 0, 1, 1, 1, 0, 1], {2, 3}, (0, 6), 58
    x0 = (600 - len(nums) * w) / 2
    fills = {i: c.t["accent_soft"] for i in range(win[0], win[1] + 1)}
    fills.update({i: c.t["orange"] for i in flip})
    cells(c, ["" if i in flip else v for i, v in enumerate(nums)], x0, 40, w, fills=fills, size=18, h=48)
    for i in range(len(nums)):
        x = x0 + (i + 0.5) * w
        c.text(x, 24, str(i), 11, c.t["text2"], path=MONO)
        if i in flip:
            c.text(x, 64, "0→1", 15, (28, 28, 30), path=MONO_BOLD)
    l, r = x0 + win[0] * w + 4, x0 + (win[1] + 1) * w - 4
    c.line([(l, 102), (l, 112), (r, 112), (r, 102)], c.t["accent"], 2)
    c.text((l + r) / 2, 136, str(win[1] - win[0] + 1), 18, c.t["accent"], path=MONO_BOLD)
    return c


def fig_provinces(theme):
    c = Canvas(600, 220, theme)
    grid(c, [[1, 1, 0], [1, 1, 0], [0, 0, 1]], 70, 38, 48,
         fills={(0, 0): c.t["water_soft"], (0, 1): c.t["water_soft"], (1, 0): c.t["water_soft"], (1, 1): c.t["water_soft"],
                (2, 2): c.t["orange"]})
    for i in range(3):
        c.text(94 + i * 48, 24, str(i), 12, c.t["text2"], path=MONO)
        c.text(54, 62 + i * 48, str(i), 12, c.t["text2"], path=MONO)
    c.arrow(240, 110, 290, 110, c.t["text2"], 2)
    pts = {0: (350, 65), 1: (440, 150), 2: (535, 75)}
    c.line([pts[0], pts[1]], c.t["water"], 4)
    for i, (x, y) in pts.items():
        c.circle(x, y, 24, fill=c.t["orange"] if i == 2 else c.t["water"])
        c.text(x, y, str(i), 18, (28, 28, 30) if i == 2 else white(c), path=MONO_BOLD)
    return c


def fig_split_sum(theme):
    c = Canvas(600, 180, theme)
    nums, cut, w, gap = [7, 2, 5, 10, 8], 3, 78, 34
    x0 = (600 - len(nums) * w - gap) / 2
    cells(c, nums[:cut], x0, 34, w, fills={i: c.t["water_soft"] for i in range(cut)}, size=20, h=54)
    x1 = x0 + cut * w + gap
    cells(c, nums[cut:], x1, 34, w, fills={i: c.t["accent_soft"] for i in range(2)}, size=20, h=54)
    xm = x0 + cut * w + gap / 2
    for y in range(20, 106, 14):
        c.line([(xm, y), (xm, y + 7)], c.t["text2"], 2)
    for l, n, s, col in ((x0, cut, "14", c.t["text2"]), (x1, 2, "18", c.t["accent"])):
        c.line([(l + 5, 100), (l + 5, 110), (l + n * w - 5, 110), (l + n * w - 5, 100)], col, 2)
        c.text(l + n * w / 2, 136, s, 20, col, path=MONO_BOLD)
    return c


def fig_perimeter(theme):
    g = [[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]
    w, x0, y0 = 58, 184, 24
    c = Canvas(600, 280, theme)
    grid(c, [[""] * 4 for _ in g], x0, y0, w, {(i, j): c.t["accent_soft"] if v else c.t["water_soft"] for i, r in enumerate(g) for j, v in enumerate(r)})
    land = lambda i, j: 0 <= i < 4 and 0 <= j < 4 and g[i][j]
    for i in range(4):
        for j in range(4):
            if not land(i, j):
                continue
            x, y = x0 + j * w, y0 + i * w
            for di, dj, a, b in ((-1, 0, (x, y), (x + w, y)), (1, 0, (x, y + w), (x + w, y + w)), (0, -1, (x, y), (x, y + w)), (0, 1, (x + w, y), (x + w, y + w))):
                if not land(i + di, j + dj):
                    c.line([a, b], c.t["accent"], 5)
    return c


def fig_life(theme):
    c = Canvas(600, 220, theme)
    a, b, w = [[0, 1, 0]] * 3, [[0, 0, 0], [1, 1, 1], [0, 0, 0]], 56
    for g, x0 in ((a, 70), (b, 362)):
        grid(c, [["" if v else 0 for v in r] for r in g], x0, 26, w, {(i, j): c.t["accent"] if v else c.t["empty"] for i, r in enumerate(g) for j, v in enumerate(r)})
        for i, r in enumerate(g):
            for j, v in enumerate(r):
                if v:
                    c.text(x0 + j * w + w / 2, 26 + i * w + w / 2, "1", 16, white(c), path=MONO_BOLD)
    c.text(300, 110, "→", 34, c.t["text2"], path=FONT_BOLD)
    return c


FIGURES = {
    "container": ("0025-container-with-most-water", fig_container),
    "trap": ("0021-trapping-rain-water", fig_trap),
    "histogram": ("0033-largest-rectangle-in-histogram", fig_histogram),
    "rotate": ("0026-rotate-image", fig_rotate),
    "spiral": ("0027-spiral-matrix", fig_spiral),
    "houses": ("0028-house-robber", fig_houses),
    "minutes": ("0029-rotting-oranges", fig_minutes),
    "invert": ("0030-invert-binary-tree", fig_invert),
    "reverse": ("0031-reverse-linked-list", fig_reverse),
    "intervals": ("0032-merge-intervals", fig_intervals),
    "islands": ("0018-number-of-islands", fig_islands),
    "subarray": ("0035-maximum-subarray", fig_subarray),
    "prefix": ("0036-product-of-array-except-self", fig_prefix),
    "decisions": ("0037-subsets", fig_decisions),
    "bst": ("0038-validate-binary-search-tree", fig_bst),
    "subarrays": ("0039-subarray-sum-equals-k", fig_subarrays),
    "courses": ("0040-course-schedule", fig_courses),
    "redundant": ("0041-redundant-connection", fig_redundant),
    "delay": ("0042-network-delay-time", fig_delay),
    "table": ("0043-edit-distance", fig_table),
    "middle": ("0048-middle-of-the-linked-list", fig_middle),
    "pascal": ("0052-pascals-triangle", fig_pascal),
    "squares": ("0053-squares-of-a-sorted-array", fig_squares),
    "rotated": ("0057-search-in-rotated-sorted-array", fig_rotated),
    "rotated-min": ("0058-find-minimum-in-rotated-sorted-array", fig_rotated_min),
    "temps": ("0059-daily-temperatures", fig_temps),
    "levels": ("0060-binary-tree-level-order-traversal", fig_levels),
    "kth": ("0061-kth-smallest-element-in-a-bst", fig_kth),
    "word-grid": ("0062-word-search", fig_word_grid),
    "lis": ("0065-longest-increasing-subsequence", fig_lis),
    "unique-paths": ("0066-unique-paths", fig_unique_paths),
    "jump": ("0070-jump-game", fig_jump),
    "oceans": ("0072-pacific-atlantic-water-flow", fig_oceans),
    "surrounded": ("0073-surrounded-regions", fig_surrounded),
    "min-path": ("0074-minimum-path-sum", fig_min_path),
    "lcs": ("0075-longest-common-subsequence", fig_lcs),
    "colors": ("0077-sort-colors", fig_colors),
    "duplicate": ("0078-find-the-duplicate-number", fig_duplicate),
    "window": ("0079-sliding-window-maximum", fig_window),
    "min-window": ("0080-minimum-window-substring", fig_min_window),
    "max-path": ("0081-binary-tree-maximum-path-sum", fig_max_path),
    "build": ("0082-construct-binary-tree-from-preorder-and-inorder-traversal", fig_build),
    "diameter": ("0083-diameter-of-binary-tree", fig_diameter),
    "balanced": ("0084-balanced-binary-tree", fig_balanced),
    "path-sum": ("0085-path-sum", fig_path_sum),
    "nth": ("0086-remove-nth-node-from-end-of-list", fig_nth),
    "add-two": ("0087-add-two-numbers", fig_add_two),
    "queens": ("0089-n-queens-ii", fig_queens),
    "balloons": ("0091-burst-balloons", fig_balloons),
    "ladder": ("0093-word-ladder", fig_ladder),
    "non-overlap": ("0097-non-overlapping-intervals", fig_non_overlap),
    "insert": ("0098-insert-interval", fig_insert),
    "rotate-array": ("0100-rotate-array", fig_rotate_array),
    "zeroes": ("0101-set-matrix-zeroes", fig_zeroes),
    "max-square": ("0109-maximal-square", fig_max_square),
    "matrix-search": ("0114-search-a-2d-matrix", fig_matrix_search),
    "right-view": ("0118-binary-tree-right-side-view", fig_right_view),
    "sudoku": ("0127-valid-sudoku", fig_sudoku),
    "swim": ("0128-swim-in-rising-water", fig_swim),
    "lca-bst": ("0134-lowest-common-ancestor-of-a-binary-search-tree", fig_lca_bst),
    "subtree": ("0135-subtree-of-another-tree", fig_subtree),
    "symmetric": ("0136-symmetric-tree", fig_symmetric),
    "good-nodes": ("0137-count-good-nodes-in-binary-tree", fig_good_nodes),
    "lca": ("0138-lowest-common-ancestor-of-a-binary-tree", fig_lca),
    "valid-tree": ("0142-graph-valid-tree", fig_valid_tree),
    "flights-graph": ("0143-cheapest-flights-within-k-stops", fig_flights),
    "jump2": ("0145-jump-game-ii", fig_jump2),
    "partition": ("0146-partition-labels", fig_partition),
    "max-island": ("0148-max-area-of-island", fig_max_island),
    "obstacles": ("0155-unique-paths-ii", fig_paths_obstacle),
    "triangle": ("0157-triangle", fig_triangle),
    "robber-tree": ("0158-house-robber-iii", fig_robber3),
    "timeline": ("0159-meeting-rooms-ii", fig_meeting),
    "components": ("0161-number-of-connected-components-in-an-undirected-graph", fig_components),
    "lip": ("0162-longest-increasing-path-in-a-matrix", fig_lip),
    "words": ("0163-word-search-ii", fig_words),
    "clear-path": ("0167-shortest-path-in-binary-matrix", fig_binary_path),
    "reverse-part": ("0168-reverse-linked-list-ii", fig_reverse_between),
    "arrows": ("0170-minimum-number-of-arrows-to-burst-balloons", fig_arrows),
    "falling": ("0173-minimum-falling-path-sum", fig_falling),
    "staircase": ("0180-search-a-2d-matrix-ii", fig_staircase),
    "safe-states": ("0188-find-eventual-safe-states", fig_safe_states),
    "remainders": ("0190-continuous-subarray-sum", fig_remainders),
    "root-trie": ("0191-replace-words", fig_root_trie),
    "points-line": ("0192-max-points-on-a-line", fig_points_line),
    "perm-blocks": ("0193-permutation-sequence", fig_perm_blocks),
    "effort": ("0194-path-with-minimum-effort", fig_effort),
    "shortest-k": ("0195-shortest-subarray-with-sum-at-least-k", fig_shortest_k),
    "trim": ("0196-trim-a-binary-search-tree", fig_trim),
    "lis-k": ("0197-longest-increasing-subsequence-ii", fig_lis_k),
    "xor-bits": ("0198-maximum-xor-of-two-numbers-in-an-array", fig_xor_bits),
    "digits": ("0200-count-good-numbers", fig_digits),
    "semesters": ("0201-parallel-courses", fig_semesters),
    "jump6": ("0203-jump-game-vi", fig_jump6),
    "queries": ("0204-minimum-interval-to-include-each-query", fig_queries),
    "merge-lists": ("0011-merge-two-sorted-lists", fig_merge_lists),
    "depth": ("0012-maximum-depth-of-binary-tree", fig_depth),
    "stock": ("0013-best-time-to-buy-and-sell-stock", fig_stock),
    "bsearch": ("0014-binary-search", fig_bsearch),
    "move-zeroes": ("0015-move-zeroes", fig_move_zeroes),
    "same-tree": ("0049-same-tree", fig_same_tree),
    "pal-list": ("0088-palindrome-linked-list", fig_pal_list),
    "stock2": ("0111-best-time-to-buy-and-sell-stock-ii", fig_stock2),
    "merge-sorted": ("0122-merge-sorted-array", fig_merge_sorted),
    "closest": ("0140-k-closest-points-to-origin", fig_closest),
    "next-perm": ("0151-next-permutation", fig_next_perm),
    "zigzag": ("0171-binary-tree-zigzag-level-order-traversal", fig_zigzag),
    "circular": ("0172-next-greater-element-ii", fig_circular),
    "kth-matrix": ("0179-kth-smallest-element-in-a-sorted-matrix", fig_kth_matrix),
    "dedup": ("0182-remove-duplicates-from-sorted-list", fig_dedup),
    "odd-even": ("0183-odd-even-linked-list", fig_odd_even),
    "swap-pairs": ("0184-swap-nodes-in-pairs", fig_swap_pairs),
    "rotate-list": ("0185-rotate-list", fig_rotate_list),
    "sort-list": ("0186-sort-list", fig_sort_list),
    "partition-list": ("0187-partition-list", fig_partition_list),
    "car-pool": ("0206-car-pooling", fig_car_pool),
    "stick": ("0207-minimum-cost-to-cut-a-stick", fig_stick),
    "buses": ("0208-bus-routes", fig_buses),
    "pivot": ("0214-find-pivot-index", fig_pivot),
    "ones": ("0217-max-consecutive-ones-iii", fig_ones),
    "provinces": ("0218-number-of-provinces", fig_provinces),
    "perimeter": ("0231-island-perimeter", fig_perimeter),
    "life": ("0232-game-of-life", fig_life),
    "split-sum": ("0220-split-array-largest-sum", fig_split_sum),
}

if __name__ == "__main__":
    names = sys.argv[1:] or list(FIGURES)
    for name in names:
        folder, fn = FIGURES[name]
        for theme in ("light", "dark"):
            out = ROOT / folder / "img" / (f"{name}.webp" if theme == "light" else f"{name}.dark.webp")
            fn(theme).save(out)
        size = (ROOT / folder / "img" / f"{name}.webp").stat().st_size
        print(f"{name:10} {folder}  {size // 1024} KB")
