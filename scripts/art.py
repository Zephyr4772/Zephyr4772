"""The artwork used by build_assets.py: an anemone engraved in scan lines, halftone dots, and smoke.

Everything is computed, nothing is traced. Lettering is turned into outlines, because GitHub does not load fonts for SVGs.
"""
import math
import os

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

# Palatino Linotype Bold Italic (ships with Windows). Set DISPLAY_FONT to use another one.
FONT = os.environ.get("DISPLAY_FONT", "C:/Windows/Fonts/palabi.ttf")
_font = None


def lettering(s, x, y, size, fill, anchor="start", track=0.0):
    """Draw text as an outline. Returns (svg, width)."""
    global _font
    if _font is None:
        f = TTFont(FONT)
        _font = (f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    f, glyphs, cmap, upm = _font
    k = size / upm
    names = [cmap[ord(c)] for c in s]
    width = sum(glyphs[n].width * k + track for n in names) - track
    x0 = x - (width if anchor == "end" else width / 2 if anchor == "middle" else 0)
    d = []
    for n in names:
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        glyphs[n].draw(TransformPen(pen, (k, 0, 0, -k, x0, y)))
        d.append(pen.getCommands())
        x0 += glyphs[n].width * k + track
    return f'<path fill="{fill}" d="{"".join(d)}"/>', width


def _simplify(pts, tol):
    """Ramer-Douglas-Peucker, to keep the files small."""
    if len(pts) < 3:
        return pts
    keep = np.zeros(len(pts), bool)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    p = np.asarray(pts, float)
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        seg = p[b] - p[a]
        n = math.hypot(*seg) or 1e-9
        q = p[a + 1:b] - p[a]
        dist = np.abs(seg[0] * q[:, 1] - seg[1] * q[:, 0]) / n
        i = int(dist.argmax())
        if dist[i] > tol:
            m = a + 1 + i
            keep[m] = True
            stack += [(a, m), (m, b)]
    return p[keep]


def _poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def _petal(X, Y, cx, cy, ang, length, width, seed):
    """One petal: (inside, tone 0-1, height), in its own coordinates."""
    c, s = math.cos(ang), math.sin(ang)
    u = ((X - cx) * c + (Y - cy) * s) / length
    v = (-(X - cx) * s + (Y - cy) * c)
    v = v - 0.10 * length * math.sin(seed * 2.3) * u * u          # a slight bend
    uu = np.clip(u, 0, 1.2)
    lip = 1 + 0.030 * np.cos(v / width * 4 + seed)
    t = np.clip(uu / lip, 0, 1)
    half = width * np.power(np.sin(np.pi * np.power(t, 1.5)), 0.70) * (0.35 + 0.65 * np.clip(t * 1.6, 0, 1))
    half = np.maximum(half, 1e-6)
    w = v / half
    inside = (u > 0.02) & (t < 1) & (np.abs(w) < 1)
    fold = np.exp(-(w * 5) ** 2) * (1 - 0.6 * t)                   # crease down the middle
    vein = 0.5 + 0.5 * np.cos(w * 13 + np.sin(t * 5 + seed) * 0.8)
    tone = 0.80 - 0.72 * np.power(t, 0.8) + 0.30 * fold + 0.16 * vein * (1 - 0.4 * t) + 0.22 * np.clip(w, 0, 1) ** 2
    height = (1 - w ** 2) * (0.35 + 0.65 * np.sin(np.pi * np.clip(t, 0, 1)))
    return inside, tone, height


def flower_field(X, Y, cx, cy, r, turn=0.0, petals=8):
    """Layered anemone. Returns (mask, tone, height)."""
    mask = np.zeros(X.shape, bool)
    tone = np.zeros(X.shape)
    height = np.zeros(X.shape)
    order = [(k, 1.0, 0.0) for k in range(petals)] + [(k, 0.76, 0.5) for k in range(petals)]
    for i, (k, scale, off) in enumerate(order):
        a = turn + (k + off) * 2 * math.pi / petals + 0.10 * math.sin(k * 5.1 + i)
        L = r * scale * (1 + 0.09 * math.sin(k * 2.7 + off * 9))
        inside, tn, h = _petal(X, Y, cx, cy, a, L, L * 0.285, k * 1.7 + off * 4)
        # shadow this petal casts on the ones below
        sh, _, _ = _petal(X - r * 0.035, Y - r * 0.045, cx, cy, a, L * 1.02, L * 0.30, k * 1.7 + off * 4)
        tone = np.where(sh & mask, np.minimum(tone + 0.36, 1), tone)
        tone = np.where(inside, tn, tone)
        height = np.where(inside, h, height)
        mask |= inside
    d = np.hypot(X - cx, Y - cy) / r
    tone = np.where(d < 0.30, np.maximum(tone, 1.05 - d * 1.6), tone)
    return mask, np.clip(tone, 0, 1), height


def engrave(cx, cy, r, color, gap=4.0, dx=1.5, turn=0.0, invert=False, lift=5.0, lo=0.10, hi=0.92, petals=8, tol=0.12):
    """The flower as horizontal lines that swell with the tone and bend with the shape."""
    x = np.arange(cx - r * 1.15, cx + r * 1.15, dx)
    d = []
    for y0 in np.arange(cy - r * 1.15, cy + r * 1.15, gap):
        y = np.full_like(x, y0)
        m, t, h = flower_field(x, y, cx, cy, r, turn, petals)
        if invert:
            t = 1 - t
        th = gap * (lo + (hi - lo) * t) / 2
        yy = y0 - h * lift
        idx = np.flatnonzero(m)
        for run in np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1) if len(idx) else []:
            if len(run) < 3:
                continue
            top = _simplify(np.c_[x[run], yy[run] - th[run]], tol)
            bot = _simplify(np.c_[x[run], yy[run] + th[run]], tol)
            d.append(_poly(np.r_[top, bot[::-1]]))
    return f'<path fill="{color}" d="{"".join(d)}"/>'


def silhouette(cx, cy, r, fill, turn=0.0, petals=8, lift=5.0, n=720):
    """Outer edge of the flower, as a flat shape to sit under the lines."""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rr = np.linspace(0, r * 1.15, 260)
    X = cx + np.outer(rr, np.cos(a))
    Y = cy + np.outer(rr, np.sin(a))
    m, _, _ = flower_field(X, Y, cx, cy, r, turn, petals)
    edge = np.array([rr[np.flatnonzero(m[:, i])[-1]] if m[:, i].any() else 0 for i in range(n)])
    pts = _simplify(np.c_[cx + edge * np.cos(a), cy + edge * np.sin(a) - lift * 0.3], 0.35)
    return f'<path fill="{fill}" d="{_poly(pts)}"/>'


def stamens(cx, cy, r, ink, light, n=34):
    """The dark eye of the anemone."""
    b = [f'<circle cx="{cx}" cy="{cy}" r="{r * 0.115:.1f}" fill="{ink}"/>']
    spokes, tips = [], []
    for i in range(n):
        a = i * 2 * math.pi / n
        q = r * (0.19 + 0.045 * math.sin(i * 2.4) + 0.02 * math.sin(i * 5.3))
        x, y = cx + q * math.cos(a), cy + q * math.sin(a)
        spokes.append(f"M{cx + r * .11 * math.cos(a):.1f} {cy + r * .11 * math.sin(a):.1f}L{x:.1f} {y:.1f}")
        tips.append(f"M{x:.1f} {y:.1f}h0")
    w = max(r * 0.007, 0.5)
    b.append(f'<path d="{"".join(spokes)}" stroke="{ink}" stroke-width="{w:.1f}"/>')
    b.append(f'<path d="{"".join(tips)}" stroke="{ink}" stroke-width="{r * .032:.1f}" stroke-linecap="round"/>')
    seeds = []
    for i in range(26):
        q, a = r * 0.095 * math.sqrt((i + .5) / 26), i * 2.39996
        seeds.append(f"M{cx + q * math.cos(a):.1f} {cy + q * math.sin(a):.1f}h0")
    b.append(f'<path d="{"".join(seeds)}" stroke="{light}" stroke-width="{r * .013:.1f}" stroke-linecap="round"/>')
    return "".join(b)


def halftone(x0, y0, x1, y1, step, strength, color, rmax, opacity=1.0):
    """Dots on a 45 degree grid, sized by strength(x, y) in 0-1 and grouped into a few sizes."""
    buckets = {}
    j = 0
    y = y0
    while y <= y1:
        x = x0 + (step / 2 if j % 2 else 0)
        while x <= x1:
            q = round(min(max(strength(x, y), 0), 1) * 8)
            if q:
                buckets.setdefault(q, []).append(f"M{x:.0f} {y:.0f}h0")
            x += step
        y += step / 2
        j += 1
    body = "".join(f'<path stroke-width="{2 * rmax * math.sqrt(q / 8):.1f}" d="{"".join(p)}"/>' for q, p in sorted(buckets.items()))
    return f'<g stroke="{color}" stroke-linecap="round" fill="none" opacity="{opacity}">{body}</g>'


def smoke(a, b, n, color, width=0.8, peak=0.9):
    """Fine threads between two cubic curves a and b (4 points each), which cross to make the wisp twist."""
    out = []
    for i in range(n):
        t = i / (n - 1)
        p = [((1 - t) * ax + t * bx, (1 - t) * ay + t * by) for (ax, ay), (bx, by) in zip(a, b)]
        c = " ".join(f"{x:.0f} {y:.0f}" for x, y in p[1:4])
        rest = "".join("S" + f"{x1:.0f} {y1:.0f} {x2:.0f} {y2:.0f}" for (x1, y1), (x2, y2) in zip(p[4::2], p[5::2]))
        o = peak * (0.18 + 0.82 * abs(2 * t - 1) ** 1.6)
        out.append(f'<path d="M{p[0][0]:.0f} {p[0][1]:.0f}C{c}{rest}" opacity="{o:.2f}"/>')
    return f'<g fill="none" stroke="{color}" stroke-width="{width}">{"".join(out)}</g>'
