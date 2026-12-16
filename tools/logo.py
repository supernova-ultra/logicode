"""LogiCode logo: a white mark (code chevrons around a small binary tree) on an indigo→teal squircle.

    python3 tools/logo.py preview OUT.png      # contact sheet of the variants, light and dark
    python3 tools/logo.py install              # writes every platform icon from the chosen variant

All geometry is in a unit square (0..1) so the same numbers drive the PNGs, the SVG and the Flutter painter.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDIGO = (88, 86, 214)       # app accent, light theme
TEAL = (0, 199, 190)
WHITE = (255, 255, 255)
SS = 4                       # supersampling factor


# ---------------------------------------------------------------- shapes

def squircle(n=5.0, steps=720):
    """iOS-like superellipse |x|^n + |y|^n = 1, as points in the unit square."""
    pts = []
    for k in range(steps):
        t = 2 * math.pi * k / steps
        c, s = math.cos(t), math.sin(t)
        x = math.copysign(abs(c) ** (2 / n), c)
        y = math.copysign(abs(s) ** (2 / n), s)
        pts.append((0.5 + 0.5 * x, 0.5 + 0.5 * y))
    return pts


def bezier(p0, p1, p2, p3, steps=40):
    out = []
    for k in range(steps + 1):
        t = k / steps
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def brace(x_tip, x_back, top, bottom, flip=False):
    """A curly brace as a polyline. x_tip is the middle point, x_back the vertical spine."""
    mid = (top + bottom) / 2
    h = bottom - top
    end = x_back + (x_back - x_tip) * 0.75           # where the arms end
    r = h * 0.2
    pts = []
    pts += bezier((end, top), (x_back, top), (x_back, top), (x_back, top + r))
    pts += [(x_back, mid - r)]
    pts += bezier((x_back, mid - r), (x_back, mid), (x_back, mid), (x_tip, mid))[1:]
    pts += bezier((x_tip, mid), (x_back, mid), (x_back, mid), (x_back, mid + r))[1:]
    pts += [(x_back, bottom - r)]
    pts += bezier((x_back, bottom - r), (x_back, bottom), (x_back, bottom), (end, bottom))[1:]
    if flip:
        pts = [(1 - x, y) for x, y in pts]
    return pts


# The mark: what is drawn in white, in unit coordinates.
#   strokes: (points, width) polylines with round caps and joins
#   dots:    (x, y, radius) filled circles
def mark(variant):
    strokes, dots = [], []
    W = 0.055                                            # stroke width
    if variant in ("braces", "braces-big"):
        k = 1.0 if variant == "braces" else 1.08
        top, bottom = 0.5 - 0.2 * k, 0.5 + 0.2 * k
        strokes.append((brace(0.17, 0.245, top, bottom), W))
        strokes.append((brace(0.17, 0.245, top, bottom, flip=True), W))
    else:                                                # chevrons
        strokes.append(([(0.295, 0.335), (0.17, 0.5), (0.295, 0.665)], W))
        strokes.append(([(0.705, 0.335), (0.83, 0.5), (0.705, 0.665)], W))
    # A small binary tree in the middle: root and two children.
    root, left, right = (0.5, 0.375), (0.385, 0.625), (0.615, 0.625)
    e = 0.04
    strokes.append(([root, left], e))
    strokes.append(([root, right], e))
    dots += [(root[0], root[1], 0.058), (left[0], left[1], 0.052), (right[0], right[1], 0.052)]
    return strokes, dots


# ---------------------------------------------------------------- raster

def gradient(size, a=INDIGO, b=TEAL):
    """Diagonal gradient, top-left a → bottom-right b, eased toward a."""
    g = Image.new("RGB", (size, size))
    px = g.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * (size - 1))
            t = t ** 1.35
            px[x, y] = tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return g


def draw_mark(img, variant, scale=1.0, color=WHITE):
    """Draws the mark on img (RGBA, square), shrunk around the centre by scale."""
    S = img.size[0]
    d = ImageDraw.Draw(img)
    f = lambda p: ((0.5 + (p[0] - 0.5) * scale) * S, (0.5 + (p[1] - 0.5) * scale) * S)
    strokes, dots = mark(variant)
    for pts, w in strokes:
        w_px = w * scale * S
        q = [f(p) for p in pts]
        d.line(q, fill=color, width=round(w_px), joint="curve")
        for x, y in (q[0], q[-1]):
            r = w_px / 2
            d.ellipse((x - r, y - r, x + r, y + r), fill=color)
    for x, y, r in dots:
        cx, cy = f((x, y))
        rr = r * scale * S
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=color)


def icon(size, variant="chevrons", shape="squircle", inset=0.0, mark_scale=1.0):
    """The app icon at size×size. shape: squircle (transparent corners) or full (full-bleed square)."""
    S = size * SS
    bg = gradient(max(64, size)).resize((S, S), Image.BICUBIC).convert("RGBA")
    draw_mark(bg, variant, mark_scale)
    if shape == "full":
        return bg.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (S, S), 0)
    pad = inset * S
    pts = [(pad + x * (S - 2 * pad), pad + y * (S - 2 * pad)) for x, y in squircle()]
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    out.paste(bg, (0, 0), mask)
    return out.resize((size, size), Image.LANCZOS)


def foreground(size, variant="chevrons", mark_scale=1.0):
    """White mark only, transparent background (Android adaptive foreground)."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw_mark(img, variant, mark_scale)
    return img.resize((size, size), Image.LANCZOS)


def svg(variant="chevrons"):
    """The icon as SVG, for the README and any later design work."""
    sq = " ".join(f"{x * 1024:.1f},{y * 1024:.1f}" for x, y in squircle(steps=240))
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">',
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="#{INDIGO[0]:02x}{INDIGO[1]:02x}{INDIGO[2]:02x}"/>'
        f'<stop offset="1" stop-color="#{TEAL[0]:02x}{TEAL[1]:02x}{TEAL[2]:02x}"/></linearGradient></defs>',
        f'<polygon points="{sq}" fill="url(#g)"/>',
    ]
    strokes, dots = mark(variant)
    for pts, w in strokes:
        p = " ".join(f"{x * 1024:.1f},{y * 1024:.1f}" for x, y in pts)
        parts.append(f'<polyline points="{p}" fill="none" stroke="#fff" stroke-width="{w * 1024:.1f}" '
                     'stroke-linecap="round" stroke-linejoin="round"/>')
    for x, y, r in dots:
        parts.append(f'<circle cx="{x * 1024:.1f}" cy="{y * 1024:.1f}" r="{r * 1024:.1f}" fill="#fff"/>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def wordmark(height, dark=False, variant="chevrons"):
    """Icon + "LogiCode" text, for the README header."""
    S = height * SS
    font_path = None
    # Inter (SIL Open Font License) — the app's UI font, so the wordmark matches the app.
    for c in [os.path.join(ROOT, "tools", "fonts", "Inter-Bold.ttf"),
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(c):
            font_path = c
            break
    font = ImageFont.truetype(font_path, int(S * 0.56))
    text_w = ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength("LogiCode", font=font)
    W = int(S + S * 0.28 + text_w + S * 0.1)
    img = Image.new("RGBA", (W, S), (0, 0, 0, 0))
    img.alpha_composite(icon(height, variant).resize((S, S), Image.LANCZOS))
    d = ImageDraw.Draw(img)
    x = S * 1.28
    color_logi = (255, 255, 255) if dark else (28, 28, 30)
    color_code = (125, 122, 255) if dark else INDIGO
    d.text((x, S / 2), "Logi", font=font, fill=color_logi, anchor="lm")
    d.text((x + d.textlength("Logi", font=font), S / 2), "Code", font=font, fill=color_code, anchor="lm")
    return img.resize((W // SS, height), Image.LANCZOS)


# ---------------------------------------------------------------- outputs

CHOSEN = "chevrons"


def preview(out):
    variants = ["braces", "braces-big", "chevrons"]
    cell = 260
    sheet = Image.new("RGB", (cell * len(variants), cell * 2 + 40), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    d.rectangle((0, cell + 20, sheet.size[0], sheet.size[1]), fill=(0, 0, 0))
    for i, v in enumerate(variants):
        big = icon(180, v)
        small = [icon(s, v) for s in (64, 32, 16)]
        for row, y0 in ((0, 10), (1, cell + 30)):
            sheet.paste(big, (i * cell + 10, y0), big)
            yy = y0
            for s in small:
                sheet.paste(s, (i * cell + 200, yy), s)
                yy += s.size[1] + 10
        d.text((i * cell + 10, cell - 8), v, fill=(0, 0, 0))
    sheet.save(out)


def install(variant=CHOSEN):
    app = os.path.join(ROOT, "app")
    web = os.path.join(app, "web")
    # Web: plain icons keep the squircle; maskable ones are full-bleed with the mark inside the safe circle.
    icon(512, variant).save(os.path.join(web, "icons", "Icon-512.png"))
    icon(192, variant).save(os.path.join(web, "icons", "Icon-192.png"))
    icon(512, variant, shape="full", mark_scale=0.8).save(os.path.join(web, "icons", "Icon-maskable-512.png"))
    icon(192, variant, shape="full", mark_scale=0.8).save(os.path.join(web, "icons", "Icon-maskable-192.png"))
    icon(64, variant).save(os.path.join(web, "favicon.png"))
    # Android: legacy icons for old launchers, adaptive (background + foreground) for Android 8+.
    res = os.path.join(app, "android", "app", "src", "main", "res")
    for name, px in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]:
        d = os.path.join(res, f"mipmap-{name}")
        os.makedirs(d, exist_ok=True)
        icon(px, variant, inset=0.06).save(os.path.join(d, "ic_launcher.png"))
        adaptive = px * 108 // 48                          # 108 dp canvas, 72 dp visible
        icon(adaptive, variant, shape="full", mark_scale=0).save(os.path.join(d, "ic_launcher_background.png"))
        foreground(adaptive, variant, mark_scale=66 / 108).save(os.path.join(d, "ic_launcher_foreground.png"))
    any_dpi = os.path.join(res, "mipmap-anydpi-v26")
    os.makedirs(any_dpi, exist_ok=True)
    with open(os.path.join(any_dpi, "ic_launcher.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n'
                '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                '    <background android:drawable="@mipmap/ic_launcher_background"/>\n'
                '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
                '    <monochrome android:drawable="@mipmap/ic_launcher_foreground"/>\n'
                '</adaptive-icon>\n')
    # Branding files for the README and later design work.
    brand = os.path.join(ROOT, "branding")
    os.makedirs(brand, exist_ok=True)
    icon(1024, variant).save(os.path.join(brand, "logo-1024.png"))
    with open(os.path.join(brand, "logo.svg"), "w") as f:
        f.write(svg(variant))
    wordmark(128).save(os.path.join(brand, "logo-wordmark.png"))
    wordmark(128, dark=True).save(os.path.join(brand, "logo-wordmark-dark.png"))
    print("icons written")


if __name__ == "__main__":
    if sys.argv[1] == "preview":
        preview(sys.argv[2])
    elif sys.argv[1] == "install":
        install()
