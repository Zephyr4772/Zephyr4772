"""Builds the light and dark SVG graphics used in README.md.

Run:  python scripts/build_assets.py   (needs numpy and fonttools, writes into assets/)

Counts come from scripts/data.json. When the blog repository is checked out next to this one, they are refreshed
from its _data/oss.yml first (needs pyyaml), and the sentence with the totals in README.md is updated too.
"""
import json
import math
import os
import re
from collections import Counter
from xml.sax.saxutils import escape

from art import engrave, halftone, lettering, silhouette, smoke, stamens

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "assets")
DATA = os.path.join(HERE, "data.json")
BLOG = os.path.join(ROOT, "..", "zephyr4772.github.io", "_data", "oss.yml")
W = 880
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# bg: panel. ink/muted: text. petal/engrave: the flower. smoke, dot: background. accent: the mark that matters.
THEMES = {
    "light": dict(bg="#f8f1e4", ink="#15324f", text="#15324f", muted="#4a6580", line="#dccfb8", soft="#ebe1cd",
                  petal="#a9d6fa", engrave="#2f7fc4", smoke="#5fb0ea", dot="#a9d6fa", eye="#15324f",
                  accent="#1f6fb2", plain="#8b9aa6", invert=False),
    "dark": dict(bg="#0a1826", ink="#f6eedf", text="#f6eedf", muted="#a9bccb", line="#24405a", soft="#142a3e",
                 petal="#1b2f63", engrave="#8fb2ff", smoke="#63d2e6", dot="#1f4a60", eye="#060d16",
                 accent="#8fb2ff", plain="#6d8296", invert=True),
}

# ----------------------------------------------------------------- DATA
NAME = "Sinhal Joshi"
TAGLINE = ["I build LLM agent systems, and", "hunt the bugs that never crash."]

LINKS = [("blog", "Blog"), ("oss", "Open source"), ("hf", "Hugging Face"),
         ("linkedin", "LinkedIn"), ("email", "Email"), ("resume", "Resume")]

# label, what was measured, before, after, axis max, display before, display after, better
FIXES = [
    ("MOABB #1456", "TDCA accuracy, one subject, 1 s of EEG", 0.289, 0.861, 1, "0.289", "0.861", "higher"),
    ("nnU-Net #3122", "Dice with the ignore label, synthetic run", 0.158, 0.979, 1, "0.158", "0.979", "higher"),
    ("evalscope #2587", "SIQA accuracy, Qwen2.5-1.5B", 41.4, 58.8, 100, "41.4%", "58.8%", "higher"),
    ("SAELens #861", "Unexplained variance, one Pythia layer", 0.337, 0.094, 0.4, "0.337", "0.094", "lower"),
    ("unstructured #4978", "Chunks mixing pages, 368-page deck", 170, 0, 200, "170", "0", "lower"),
    ("GLiNER #425", "WNUT-17 F1 without labels: inflated → real", 64, 44, 100, "64", "44", "honest"),
]


def counts():
    """Merged pull requests by area, projects and open pull requests."""
    if os.path.exists(BLOG):
        import yaml
        with open(BLOG, encoding="utf-8") as f:
            d = yaml.safe_load(f)
        areas = Counter(x["area"] for x in d["merged"])
        new = dict(merged=len(d["merged"]), projects=len({x["repo"] for x in d["merged"]}), open=d["open_total"],
                   areas=dict(sorted(areas.items(), key=lambda kv: (-kv[1], kv[0]))))
        with open(DATA, "w", encoding="utf-8", newline="\n") as f:
            json.dump(new, f, indent=2)
            f.write("\n")
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


# ----------------------------------------------------------------- helpers
def e(s):
    return escape(str(s), {'"': "&quot;"})


def text(x, y, s, size, fill, weight=400, anchor="start"):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    w = f' font-weight="{weight}"' if weight != 400 else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}"{w}{a}>{e(s)}</text>'


def rect(x, y, w, h, fill="none", stroke=None, sw=1, rx=0, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s}{d}/>'


def line(x1, y1, x2, y2, stroke, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def arrow(x1, y, x2, c):
    return line(x1, y, x2, y, c, 1.5) + f'<path d="M{x2 - 5:.1f} {y - 4:.1f}L{x2:.1f} {y:.1f}L{x2 - 5:.1f} {y + 4:.1f}" fill="none" stroke="{c}" stroke-width="1.5"/>'


def svg(w, h, alt, body, t=None, rx=12, style=""):
    """A panel, or with t=None only the drawing on a transparent background."""
    if t:
        body = f'<clipPath id="p"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#p)">{rect(0, 0, w, h, t["bg"])}{body}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{e(alt)}" font-family="{SANS}"><title>{e(alt)}</title>{style}{body}</svg>\n')


def save(name, build):
    for mode, t in THEMES.items():
        with open(os.path.join(OUT, f"{name}-{mode}.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build(t))


def bloom(x, y, r, t, turn=0.0):
    """A small flower: six petals in front of six, with a line down each."""
    k = r / 10.6
    fill = t["petal"] if not t["invert"] else "#3d5cb0"
    petal, crease = "M0-1.5C-5-4-5-10 0-10.6C5-10 5-4 0-1.5", "M0-3.5V-8"
    out = []
    for off, scale in ((30, 1.0), (0, 0.82)):
        for a in range(0, 360, 60):
            out.append(f'<g transform="rotate({a + off}) scale({scale})"><path d="{petal}" fill="{fill}"/><path d="{crease}" fill="none"/></g>')
    return (f'<g transform="translate({x} {y}) rotate({math.degrees(turn):.0f}) scale({k:.2f})"><g stroke="{t["engrave"]}" stroke-width=".7" '
            f'stroke-linecap="round">{"".join(out)}</g><circle r="2.4" fill="{t["eye"]}"/></g>')


def corner(w, t, reach=100):
    """Halftone fading out from the top right corner."""
    return halftone(w - reach - 20, 0, w + 6, reach, 11,
                    lambda x, y: 0.55 * max(0, 1 - math.hypot(w - x, y) / reach) ** 1.2, t["dot"], 4.4, 0.8)


# ----------------------------------------------------------------- components
def banner(t):
    h, cx, cy, r = 400, 684, 184, 206
    dots = halftone(330, -6, W, h + 6, 12,
                    lambda x, y: min(.62, max(0, 1.12 - math.hypot((x - 780) / 400, (y - 130) / 330)) ** 1.5), t["dot"], 5, .8)
    back = smoke([(-60, 397), (150, 300), (260, 440), (440, 372), (640, 300), (940, 246)],
                 [(-60, 343), (120, 420), (330, 330), (470, 400), (700, 440), (940, 182)], 30, t["smoke"], .8)
    front = smoke([(400, 460), (520, 250), (600, 430), (720, 350), (830, 280), (940, 350)],
                  [(520, 450), (500, 330), (690, 300), (740, 372), (800, 440), (940, 230)], 34, t["smoke"], .9)
    b = [dots, f'<g class="a">{back}</g>', silhouette(cx, cy, r, t["petal"], .2),
         engrave(cx, cy, r, t["engrave"], turn=.2, invert=t["invert"]), stamens(cx, cy, r, t["eye"], t["petal"]),
         f'<g class="b">{front}</g>', bloom(436, 70, 26, t, .5), bloom(478, 214, 15, t, 1.0)]
    first, last = NAME.split()
    b += [lettering(first, 46, 138, 106, t["ink"], track=-1)[0], lettering(last, 46, 232, 106, t["ink"], track=-1)[0]]
    b += [text(48, 284 + i * 31, s, 24, t["ink"]) for i, s in enumerate(TAGLINE)]
    style = ("<style>@media (prefers-reduced-motion:no-preference){.a{animation:d 17s ease-in-out infinite alternate}"
             ".b{animation:d 11s ease-in-out infinite alternate-reverse}}"
             "@keyframes d{from{transform:translate(-16px,3px)}to{transform:translate(16px,-4px)}}</style>")
    return svg(W, h, f"{NAME}. {' '.join(TAGLINE)}", "".join(b), t, 14, style)


def link_button(label, t):
    w = round(len(label) * 7.9 + 34)
    return svg(w, 36, label, text(w / 2, 23.5, label, 15, t["ink"], 600, "middle"), t, 18)


def wisp(t):
    b = smoke([(-10, 30), (150, 0), (300, 60), (440, 30), (640, 0), (890, 34)],
              [(-10, 38), (170, 60), (270, 0), (440, 34), (600, 64), (890, 22)], 18, t["smoke"], .8)
    return svg(W, 64, "", b + bloom(440, 32, 26, t, .3))


def symbols(t):
    """Small flower and bud, repeated once per pull request."""
    petals = "".join(f'<path transform="rotate({a})" d="M0-1.5C-4.6-4-4.4-10 0-10.6C4.4-10 4.6-4 0-1.5"/>' for a in range(0, 360, 60))
    fill = t["petal"] if not t["invert"] else "#3d5cb0"
    return (f'<defs><g id="f"><g fill="{fill}" stroke="{t["engrave"]}" stroke-width=".9">{petals}</g><circle r="2.7" fill="{t["eye"]}"/></g>'
            f'<g id="u"><path d="M0 3Q1 7-1 11" fill="none" stroke="{t["smoke"]}" stroke-width="1.2"/><path d="M0 4C-5.5 2-4-4 .5-7.5C4-4 5 2 0 4Z" fill="{fill}" stroke="{t["engrave"]}" stroke-width=".9"/></g></defs>')


def garden(t, d):
    top, rh, x0, step = 132, 37, 166, 29
    rows = list(d["areas"].items())
    y_bud = top + rh * len(rows) + 22
    per = 40
    bud_rows = math.ceil(d["open"] / per)
    h = y_bud + bud_rows * 27 + 6
    b = [symbols(t), corner(W, t, 130), lettering(f"{d['merged']} in bloom, {d['open']} in bud", 30, 58, 42, t["ink"])[0],
         text(32, 88, f"One flower for every pull request merged into someone else's project, {d['projects']} projects so far.", 17, t["muted"])]
    for i, (lab, n) in enumerate(rows):
        y = top + i * rh
        end = x0 + (n - 1) * step
        b.append(text(32, y + 6, lab, 17, t["text"]))
        if n > 1:
            b.append(f'<path d="M{x0} {y}' + "".join(f"q{step / 2} {5 if k % 2 else -5} {step} 0" for k in range(n - 1)) +
                     f'" fill="none" stroke="{t["smoke"]}" stroke-width="1.2" opacity=".7"/>')
        for k in range(n):
            b.append(f'<use href="#f" transform="translate({x0 + k * step} {y + (2.5 if k % 2 else -2.5)}) rotate({(k * 47 + i * 23) % 60}) scale(1.22)"/>')
        b.append(text(end + 26, y + 6, n, 17, t["ink"], 700))
    b.append(line(32, y_bud - 24, W - 32, y_bud - 24, t["line"]))
    b.append(text(32, y_bud + 7, "In review", 17, t["text"]))
    for k in range(d["open"]):
        b.append(f'<use href="#u" x="{x0 + k % per * 17.3:.1f}" y="{y_bud + k // per * 27}"/>')
    alt = (f"{d['merged']} pull requests merged into {d['projects']} projects, drawn as flowers by area: " +
           ", ".join(f"{a} {n}" for a, n in rows) + f". {d['open']} more are in review, drawn as buds.")
    return svg(W, h, alt, "".join(b), t)


def fixes(t):
    rh, top = 58, 122
    h = top + rh * len(FIXES) + 4
    b = [symbols(t), corner(W, t, 100), lettering("What one quiet bug was hiding", 30, 58, 38, t["ink"])[0],
         f'<circle cx="38" cy="83" r="5.5" fill="none" stroke="{t["plain"]}" stroke-width="2"/>', text(51, 89, "before the fix", 16, t["muted"]),
         f'<use href="#f" x="172" y="83"/>', text(189, 89, "after it. Each line has its own scale, starting at 0.", 16, t["muted"])]
    tx0, tx1 = 430, 690
    for i, (lab, what, before, after, mx, db, da, better) in enumerate(FIXES):
        y = top + i * rh + 14
        b.append(text(32, y, lab, 18, t["ink"], 700))
        b.append(text(32, y + 21, what, 15, t["muted"]))
        yy = y + 3
        xb, xa = (tx0 + (tx1 - tx0) * min(v / mx, 1) for v in (before, after))
        b.append(line(tx0, yy, tx1, yy, t["line"], 2))
        b.append(line(xb, yy, xa, yy, t["accent"], 3))
        b.append(f'<circle cx="{xb:.1f}" cy="{yy}" r="6" fill="{t["bg"]}" stroke="{t["plain"]}" stroke-width="2"/>')
        b.append(f'<use href="#f" transform="translate({xa:.1f} {yy}) scale(1.05)"/>')
        b.append(text(W - 32, y + 9, f"{db} → {da}", 18, t["ink"], 700, "end"))
    alt = "Before and after one fix: " + "; ".join(f"{lab}, {what}: {db} to {da}" for lab, what, _, _, _, db, da, _ in FIXES) + "."
    return svg(W, h, alt, "".join(b), t)


# --- project cards
CW, CH = 430, 268


def card(title, question, figure, alt, t, size=31):
    b = [corner(CW, t), lettering(title, 24, 50, size, t["ink"])[0], text(25, 78, question, 15.5, t["muted"]), figure]
    return svg(CW, CH, alt, "".join(b), t)


def bar_rows(t, rows, y0, label_w, bw, gap):
    """rows: (label, fraction 0-1, value, highlighted, marker fraction or None)"""
    out = []
    for i, (lab, frac, val, hot, mark) in enumerate(rows):
        y = y0 + i * gap
        x = 25 + label_w
        out += [text(25, y + 5, lab, 15, t["text"]), rect(x, y - 5, bw, 10, t["soft"], rx=5)]
        if frac > 0:
            out.append(rect(x, y - 5, bw * frac, 10, t["accent"] if hot else t["plain"], rx=5))
        else:
            out.append(f'<circle cx="{x + 5}" cy="{y}" r="4" fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
        if mark is not None:
            out.append(line(x + bw * mark, y - 10, x + bw * mark, y + 10, t["ink"], 1.5, "3 2"))
        out.append(text(x + bw + 10, y + 5, val, 15, t["ink"], 700))
    return "".join(out)


def card_laya(t):
    fig = bar_rows(t, [("Catches a false “done”", 0, "0 of 6", True, None),
                       ("Stops DELETE FROM users;", 0, "0 of 8", True, None),
                       ("Continue/stop, AUROC", .32, "0.32", True, .5)], 122, 196, 112, 36)
    fig += text(25, 238, "Dashed line: a coin flip. Reversing it would do better.", 14, t["muted"])
    return card("laya-guard-eval", "Can a small model guard an agent's steps?", fig,
                "laya-zeroshot-agent-guard-eval: can a small model act as an agent step-guard? 61 transcripts, 244 judgments, 3 checkpoints. "
                "It caught 0 of 6 cases where the agent said done but tool output showed failures, escalated 0 of 8 destructive commands, "
                "and its continue/stop score had AUROC 0.32, below chance.", t)


def card_sc(t):
    x0, y0, aw = 25, 138, 380
    fig = text(25, 118, "Balanced accuracy, five open 7–8B models", 15, t["text"])
    fig += rect(x0, y0 - 5, aw, 10, t["soft"], rx=5) + rect(x0 + aw * .49, y0 - 5, aw * .06, 10, t["accent"], rx=3)
    fig += line(x0 + aw * .5, y0 - 10, x0 + aw * .5, y0 + 10, t["ink"], 1.5, "3 2")
    fig += text(x0, y0 + 26, "0%", 14, t["muted"]) + text(x0 + aw, y0 + 26, "100%", 14, t["muted"], anchor="end")
    fig += text(x0 + aw * .52, y0 + 26, "49–55%, a coin flip", 15, t["ink"], 700, "middle")
    fig += text(25, 200, "Mistral-7B declines to answer", 15, t["text"])
    fig += bar_rows(t, [("recent cases", 160 / 190, "160 of 190", True, None), ("old cases", 0, "0 of 190", True, None)], 222, 100, 190, 24)
    return card("sc-outcome-bench", "Reasoning or recall on Supreme Court cases?", fig,
                "indian-sc-outcome-bench: 380 Indian Supreme Court judgments, predict allowed or dismissed. Five open 7-8B models score 49-55% "
                "balanced accuracy, about chance, with no visible memorisation. Mistral-7B declines to answer 160 of 190 recent cases and 0 of 190 old ones.", t)


def card_yolo(t):
    fig = bar_rows(t, [("Model version", 1.06 / 7.8, "1.06×", False, None), ("Runtime", 5.4 / 7.8, "5.4×", False, None),
                       ("Windows power mode", 1, "7.8×", True, None)], 122, 162, 160, 36)
    fig += text(25, 238, "The most each one changes latency.", 14, t["muted"])
    return card("yolo26-laptop", "What decides how fast YOLO runs on a laptop?", fig,
                "yolo26-laptop-benchmark: YOLO26 vs YOLO11 across 8 runtimes on one laptop. The model version changes latency by about 1.06x, "
                "the runtime by 5.4x, and Windows' power mode by up to 7.8x. Speed is a tie; YOLO26 is 0.6 to 0.8 mAP more accurate.", t)


def node(x, y, w, a, b, t, hot=False):
    return (rect(x, y, w, 50, t["soft"], t["accent"] if hot else None, 2, 8) + text(x + w / 2, y + 21, a, 15, t["ink"], 700, "middle") +
            text(x + w / 2, y + 39, b, 13, t["muted"], anchor="middle"))


def card_lex(t):
    y = 124
    fig = node(25, y, 82, "41,839", "judgments", t) + arrow(109, y + 25, 120, t["ink"]) + node(123, y, 84, "ChromaDB", "index", t)
    fig += arrow(209, y + 25, 220, t["ink"]) + node(223, y, 76, "passages", "retrieved", t)
    fig += rect(16, y - 9, 292, 68, "none", t["plain"], 1.5, 12, "4 3") + arrow(310, y + 25, 325, t["ink"]) + node(328, y, 78, "Gemini", "2.5-flash", t, True)
    fig += text(25, y + 80, "Stays on the device", 14, t["muted"]) + text(405, y + 80, "or a local model", 14, t["muted"], anchor="end")
    fig += text(25, 238, "Every claim links back to the judgment it came from.", 14, t["muted"])
    return card("Lex.ai", "Ask 41,839 Indian Supreme Court judgments.", fig,
                "Lex.ai: RAG over 41,839 Indian Supreme Court judgments. A local ChromaDB index with nomic-embed-text embeddings retrieves passages on the device; "
                "only retrieved passages reach Gemini 2.5-flash, with a local model as fallback. Every claim renders as a traceable case card.", t)


def card_drdata(t):
    fig = bar_rows(t, [(a, v / 100, v, hot, None) for a, v, hot in
                       [("Cancer data, clean", 97, False), ("Same, sabotaged", 60, False), ("Shop: predict profit", 60, False), ("Shop: predict returns", 30, True)]],
                   116, 160, 180, 29)
    fig += text(25, 238, "Returns: real labels did no better than shuffled ones.", 14, t["muted"])
    return card("Dr.Data", "Can this data answer this question at all?", fig,
                "Dr.Data: a pre-training audit for tabular data. Fitness scores: breast cancer clean 97, sabotaged 60 (every planted defect recovered), "
                "retail table for predicting profit 60, for predicting returns 30. Return labels scored ROC-AUC 0.48 against 0.47 to 0.53 for shuffled labels.", t)


def card_factory(t):
    y = 124
    def machine(x, s, hot=False):
        return rect(x, y, 58, 44, t["soft"], t["accent"] if hot else None, 2, 8) + text(x + 29, y + 27, s, 15, t["ink"], 700, "middle")
    fig = machine(25, "In") + arrow(86, y + 22, 97, t["ink"]) + "".join(rect(102 + k * 10, y + 11, 6, 22, t["plain"], rx=2) for k in range(2))
    fig += arrow(124, y + 22, 135, t["ink"]) + machine(139, "Cut") + arrow(200, y + 22, 211, t["ink"])
    fig += "".join(rect(216 + k * 10, y + 11, 6, 22, t["accent"], rx=2) for k in range(7)) + arrow(288, y + 22, 299, t["ink"]) + machine(303, "Paint", True)
    fig += arrow(364, y + 22, 375, t["ink"]) + rect(380, y, 24, 44, t["soft"], rx=8)
    fig += text(250, y + 66, "queue fills up", 14, t["muted"], anchor="middle") + text(334, y + 66, "bottleneck", 14, t["ink"], 700, "middle")
    fig += text(25, 238, "Then it measures which fix gives the most output.", 14, t["muted"])
    return card("factory-sim", "Find the bottleneck in any line. C++20.", fig,
                "factory-sim: a discrete-event pipeline simulator in C++20. Build a line from sources, machines, buffers and sinks, run it, watch buffers fill "
                "and machines starve or break down; it finds the bottleneck and measures which fix gives the most throughput. The line shown is an illustration.", t)


def card_gujnorm(t):
    h = 214
    b = [corner(W, t, 70), lettering("gujnorm", 30, 60, 42, t["ink"])[0],
         text(32, 94, "Indian-language AI misreads", 17, t["text"]), text(32, 117, "numbers. Half past nine, ₹1.5 lakh,", 17, t["text"]),
         text(32, 140, "₹1 crore. This fixes the text first,", 17, t["text"]), text(32, 163, "in 0.13 ms.", 17, t["text"]),
         text(400, 48, "Sentences misread out of 108, before → after", 16, t["muted"])]
    for i, (before, after) in enumerate([(59, 0), (55, 2), (56, 1)]):
        y = 80 + i * 38
        b += [text(400, y + 5, f"Voice {i + 1}", 16, t["text"]), rect(468, y - 6, 270 * before / 60, 12, t["plain"], rx=6)]
        b.append(f'<circle cx="474" cy="{y}" r="4" fill="{t["bg"]}"/>' if not after else rect(468, y - 6, max(12, 270 * after / 60), 12, t["accent"], rx=6))
        b.append(text(W - 32, y + 6, f"{before} → {after}", 18, t["ink"], 700, "end"))
    b.append(text(400, 192, "Blind listening test: 0 of 20 right before, 19 of 20 after.", 15, t["muted"]))
    return svg(W, h, "gujnorm: a Gujarati text normalizer for speech. Sarvam's Bulbul voices misread 59, 55 and 56 of 108 Gujarati sentences with numbers; "
               "after a 0.13 ms text normalizer, 0, 2 and 1. In a blind listening test, correct readings went from 0 of 20 to 19 of 20.", "".join(b), t)


# ----------------------------------------------------------------- build
if __name__ == "__main__":
    data = counts()
    os.makedirs(OUT, exist_ok=True)
    save("banner", banner)
    save("garden", lambda t: garden(t, data))
    save("fixes", fixes)
    save("wisp", wisp)
    for key, label in LINKS:
        save(f"link-{key}", lambda t, s=label: link_button(s, t))
    for name, fn in [("laya", card_laya), ("sc", card_sc), ("yolo", card_yolo), ("lex", card_lex),
                     ("drdata", card_drdata), ("factory", card_factory), ("gujnorm", card_gujnorm)]:
        save(f"card-{name}", fn)
    readme = os.path.join(ROOT, "README.md")
    with open(readme, encoding="utf-8", newline="") as f:
        old = f.read()
    new = re.sub(r"\*\*\d+ merged PRs across \d+ projects\*\*", f"**{data['merged']} merged PRs across {data['projects']} projects**", old)
    if new != old:
        with open(readme, "w", encoding="utf-8", newline="") as f:
            f.write(new)
    print("wrote", len(os.listdir(OUT)), "files,", data["merged"], "merged,", data["open"], "open")
