"""The artwork used by build_assets.py: ink smoke in scan lines, halftone dots, and block lettering.

Everything is computed, nothing is traced. Lettering is turned into outlines, because GitHub does not load fonts for SVGs.
"""
import math
import os

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

# Bahnschrift Bold Condensed (ships with Windows). Set DISPLAY_FONT to use another one.
FONT = os.environ.get("DISPLAY_FONT", "C:/Windows/Fonts/bahnschrift.ttf")
_font = None


def lettering(s, x, y, size, fill, anchor="start", track=0.0):
    """Draw text as an outline. Returns (svg, width)."""
    global _font
    if _font is None:
        f = TTFont(FONT)
        if "fvar" in f:
            f = instantiateVariableFont(f, {"wght": 700, "wdth": 75})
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


_GRIDS = np.random.default_rng(11).random((6, 64, 64))


def _noise(x, y, k):
    g = _GRIDS[k]
    xi, yi = np.floor(x).astype(int), np.floor(y).astype(int)
    u, v = x - xi, y - yi
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)

    def at(i, j):
        return g[(yi + j) % 64, (xi + i) % 64]
    return (at(0, 0) * (1 - u) + at(1, 0) * u) * (1 - v) + (at(0, 1) * (1 - u) + at(1, 1) * u) * v


def _fbm(x, y, k, octaves=2):
    return sum(0.5 ** i * _noise(x * 2 ** i + i * 7, y * 2 ** i + i * 3, (k + i) % 6) for i in range(octaves)) * 0.532


def _flow(x, y, edge):
    """Swirling field: (mass 0-1, broad folds, fine folds, fade in from the left edge)."""
    c, q = math.cos(-.5), math.sin(-.5)
    u, v = (x * c - y * q) / 330, (x * q + y * c) / 120
    wx = _fbm(u * 1.3 + 3, v * .8, 0) - .5
    wy = _fbm(u * 1.3 + 9, v * .8 + 5, 2) - .5
    p = v * 1.5 + 3.4 * wx + 1.2 * wy + .8 * np.sin(u * 3 + 2.5 * wy)
    n = _fbm(u * 1.2 + 1.5 * wx, v * .7 + 1.8 * wy + 2, 4)
    fade = np.clip((x - edge + 70 * np.sin(y / 80 + .6)) / 300, 0, 1)
    return n, 1 - np.abs(np.sin(p * math.pi * 1.15)), 1 - np.abs(np.sin(p * math.pi * 4.6)), fade


def smoke_lines(layer, color, x0, y0, x1, y1, edge, gap=4.0, dx=2.0, tol=0.2, shift=(0, 0)):
    """Smoke as horizontal lines that swell with its density. layer: "haze" or "ink"."""
    x = np.arange(x0, x1 + dx, dx, float)
    d = []
    for yy in np.arange(y0 + gap / 2, y1, gap):
        n, broad, fine, fade = _flow(x + shift[0], np.full_like(x, yy + shift[1]), edge + shift[0])
        if layer == "haze":
            t = np.clip(.25 + broad - .25 * n, 0, 1) * fade ** .7 * .95
        else:
            t = np.clip((n - .49) * 7, 0, 1.12) * (.62 + .5 * fine) * np.clip(fade * 2 - .12, 0, 1)
        th = gap * t / 2
        idx = np.flatnonzero(th > .22)
        for run in np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1) if len(idx) else []:
            if len(run) > 5 and th[run].max() > .5:
                top = _simplify(np.c_[x[run], yy - th[run]], tol)
                d.append(_poly(np.r_[top, _simplify(np.c_[x[run], yy + th[run]], tol)[::-1]]))
    return f'<path fill="{color}" d="{"".join(d)}"/>'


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
