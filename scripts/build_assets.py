"""Builds the light and dark SVG graphics used in README.md.

Run:  python scripts/build_assets.py   (needs numpy, pillow and fonttools, writes into assets/)

Counts come from scripts/data.json. When the blog repository is checked out next to this one, they are refreshed
from its _data/oss.yml first (needs pyyaml), and the sentence with the totals in README.md is updated too.
"""
import json
import math
import os
import re
from collections import Counter
from xml.sax.saxutils import escape

from art import glyph_grid, halftone, lettering, smoke_lines

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "assets")
DATA = os.path.join(HERE, "data.json")
BLOG = os.path.join(ROOT, "..", "zephyr4772.github.io", "_data", "oss.yml")
W = 880
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# haze/smoke: the two layers of smoke. edge: button underline. accent: the mark that matters.
THEMES = {
    "light": dict(bg="#ffffff", ink="#0f1a24", text="#0f1a24", muted="#4d5c69", line="#d1d9e0", soft="#eaeef2",
                  haze="#8cc8f5", smoke="#0f1a24", edge="#6cb8f2", dot="#8cc8f5", accent="#1f78bd", plain="#87929b"),
    "dark": dict(bg="#070d13", ink="#f3ecdd", text="#f3ecdd", muted="#9fb0bd", line="#1f3342", soft="#13222e",
                 haze="#1c4c68", smoke="#8fd6f7", edge="#4db4ec", dot="#1c4c68", accent="#6cc4f5", plain="#5f7484"),
}

# ----------------------------------------------------------------- DATA
NAME = "Sinhal Joshi"
TAGLINE = ["I build LLM agent systems, and", "hunt the bugs that never crash."]

LINKS = [("blog", "Blog"), ("oss", "Open source"), ("hf", "Hugging Face"),
         ("linkedin", "LinkedIn"), ("email", "Email"), ("resume", "Resume")]

POSTS = [  # file key, headline number, title on two lines
    ("indicgenbench", "3 GUESSES", ["To reproduce a paper's scores, I had to", "guess three things it never wrote down"]),
    ("gujarati", "₹1 CR → ₹1,000", ["Half past nine, ₹1.5 lakh, ₹1 crore:", "where Indian-language AI gets numbers wrong"]),
    ("harness", "7 = 7 → FALSE", ["Eval harnesses fail in two ways,", "and the quiet one is worse"]),
    ("autoinstall", "GPU → CPU", ["Ultralytics' auto-install quietly took", "my GPU away, twice"]),
    ("samecsv", "60 OR 30", ["No model can fix data that", "doesn't fit the question"]),
    ("classifier", "2019 = 2026", ["A 2019 classifier ties a 2026 decision", "model on agent guardrails"]),
]
DATASETS = [  # file key, number, name, what is in it
    ("judgments", "41,839", "Indian Supreme Court judgments", "Raw court PDFs turned into text"),
    ("outcomes", "380", "Supreme Court outcome bench", "Cross-checked outcomes, recent and old"),
    ("guard", "61", "Agent step guard bench", "Coding-agent runs for testing guard models"),
    ("pharma", "120,000+", "Indian pharma", "Drug prices, salts, makers, interactions"),
]
TOOLS = [("Models", "Python, PyTorch, transformers, vLLM"), ("Speed", "ONNX Runtime, OpenVINO, TensorRT"),
         ("Retrieval", "ChromaDB, Ollama, FastAPI"), ("Systems", "C++20, CMake")]
AWAY = [("Anime", "One Piece, Evangelion, Hell's Paradise"), ("Films", "Horror, and Eternal Sunshine"),
        ("Making", "Small browser games and toys"), ("Table", "D&D 5e")]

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


def svg(w, h, alt, body, t=None, rx=4):
    """A panel, or with t=None only the drawing on a transparent background."""
    if t:
        body = f'<clipPath id="p"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#p)">{rect(0, 0, w, h, t["bg"])}{body}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{e(alt)}" font-family="{SANS}"><title>{e(alt)}</title>{body}</svg>\n')


def save(name, build):
    for mode, t in THEMES.items():
        with open(os.path.join(OUT, f"{name}-{mode}.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build(t))


def corner(w, t, reach=100):
    """Halftone fading out from the top right corner."""
    return halftone(w - reach - 20, 0, w + 6, reach, 11,
                    lambda x, y: 0.55 * max(0, 1 - math.hypot(w - x, y) / reach) ** 1.2, t["dot"], 4.4, 0.8)


# ----------------------------------------------------------------- components
def banner(t):
    h = 400
    first, last = NAME.upper().split()
    name = lettering(first, 36, 160, 164, t["ink"], track=1)[0] + lettering(last, 36, 296, 164, t["ink"], track=1)[0]
    b = [smoke_lines("haze", t["haze"], 250, 0, W, h, 440), smoke_lines("ink", t["smoke"], 250, 0, W, h, 440),
         name]
    b += [text(38, 339 + i * 29, s, 23, t["ink"]) for i, s in enumerate(TAGLINE)]
    return svg(W, h, f"{NAME}. {' '.join(TAGLINE)}", "".join(b), t)


def link_button(label, t):
    w = round(len(label) * 7.9 + 30)
    return svg(w, 36, label, text(w / 2, 23.5, label, 15, t["ink"], 600, "middle") + rect(0, 33, w, 3, t["edge"]), t)


def strip(t):
    h = 56
    return svg(W, h, "", smoke_lines("haze", t["haze"], 0, 0, W, h, -400, shift=(420, 60)) +
               smoke_lines("ink", t["smoke"], 0, 0, W, h, -400, shift=(420, 60)), t)


def tally(t, d):
    """Merged pull requests by area."""
    top, rh, x0, full = 130, 33, 150, 670
    rows = list(d["areas"].items())
    h = top + rh * len(rows) + 6
    most = max(d["areas"].values())
    b = [corner(W, t, 130), lettering(f"{d['merged']} MERGED. {d['open']} IN REVIEW.", 30, 62, 50, t["ink"], track=.5)[0],
         text(32, 91, f"Pull requests merged into other people's projects, {d['projects']} projects so far.", 17, t["muted"])]
    for i, (lab, n) in enumerate(rows):
        y = top + i * rh
        w = full * n / most
        b += [text(32, y + 6, lab, 17, t["text"]), rect(x0, y - 9, w, 18, t["accent"] if i == 0 else t["ink"], rx=1),
              text(x0 + w + 12, y + 6, n, 17, t["ink"], 700)]
    alt = (f"{d['merged']} pull requests merged into {d['projects']} projects, by area: " +
           ", ".join(f"{a} {n}" for a, n in rows) + f". {d['open']} more are in review.")
    return svg(W, h, alt, "".join(b), t)


def fixes(t):
    rh, top = 58, 122
    h = top + rh * len(FIXES) + 4
    b = [corner(W, t, 90), lettering("WHAT ONE QUIET BUG WAS HIDING", 30, 60, 46, t["ink"], track=.5)[0],
         f'<circle cx="38" cy="83" r="5.5" fill="none" stroke="{t["plain"]}" stroke-width="2"/>', text(51, 89, "before the fix", 16, t["muted"]),
         rect(170, 76, 6, 15, t["accent"]), text(184, 89, "after it. Each line has its own scale, starting at 0.", 16, t["muted"])]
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
        b.append(rect(xa - 3, yy - 11, 6, 22, t["accent"]))
        b.append(text(W - 32, y + 9, f"{db} → {da}", 18, t["ink"], 700, "end"))
    alt = "Before and after one fix: " + "; ".join(f"{lab}, {what}: {db} to {da}" for lab, what, _, _, _, db, da, _ in FIXES) + "."
    return svg(W, h, alt, "".join(b), t)


# --- project cards
CW, CH = 430, 268


def card(title, question, figure, alt, t, size=36):
    b = [corner(CW, t), lettering(title, 24, 52, size, t["ink"], track=.4)[0], text(25, 78, question, 15.5, t["muted"]), figure]
    return svg(CW, CH, alt, "".join(b), t)


def bar_rows(t, rows, y0, label_w, bw, gap):
    """rows: (label, fraction 0-1, value, highlighted, marker fraction or None)"""
    out = []
    for i, (lab, frac, val, hot, mark) in enumerate(rows):
        y = y0 + i * gap
        x = 25 + label_w
        out += [text(25, y + 5, lab, 15, t["text"]), rect(x, y - 5, bw, 10, t["soft"], rx=1)]
        if frac > 0:
            out.append(rect(x, y - 5, bw * frac, 10, t["accent"] if hot else t["plain"], rx=1))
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
    fig += rect(x0, y0 - 5, aw, 10, t["soft"], rx=1) + rect(x0 + aw * .49, y0 - 5, aw * .06, 10, t["accent"], rx=1)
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
    return (rect(x, y, w, 50, t["soft"], t["accent"] if hot else None, 2, 2) + text(x + w / 2, y + 21, a, 15, t["ink"], 700, "middle") +
            text(x + w / 2, y + 39, b, 13, t["muted"], anchor="middle"))


def card_lex(t):
    y = 124
    fig = node(25, y, 82, "41,839", "judgments", t) + arrow(109, y + 25, 120, t["ink"]) + node(123, y, 84, "ChromaDB", "index", t)
    fig += arrow(209, y + 25, 220, t["ink"]) + node(223, y, 76, "passages", "retrieved", t)
    fig += rect(16, y - 9, 292, 68, "none", t["plain"], 1.5, 2, "4 3") + arrow(310, y + 25, 325, t["ink"]) + node(328, y, 78, "Gemini", "2.5-flash", t, True)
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
        return rect(x, y, 58, 44, t["soft"], t["accent"] if hot else None, 2, 2) + text(x + 29, y + 27, s, 15, t["ink"], 700, "middle")
    fig = machine(25, "In") + arrow(86, y + 22, 97, t["ink"]) + "".join(rect(102 + k * 10, y + 11, 6, 22, t["plain"], rx=2) for k in range(2))
    fig += arrow(124, y + 22, 135, t["ink"]) + machine(139, "Cut") + arrow(200, y + 22, 211, t["ink"])
    fig += "".join(rect(216 + k * 10, y + 11, 6, 22, t["accent"], rx=2) for k in range(7)) + arrow(288, y + 22, 299, t["ink"]) + machine(303, "Paint", True)
    fig += arrow(364, y + 22, 375, t["ink"]) + rect(380, y, 24, 44, t["soft"], rx=2)
    fig += text(250, y + 66, "queue fills up", 14, t["muted"], anchor="middle") + text(334, y + 66, "bottleneck", 14, t["ink"], 700, "middle")
    fig += text(25, 238, "Then it measures which fix gives the most output.", 14, t["muted"])
    return card("factory-sim", "Find the bottleneck in any line. C++20.", fig,
                "factory-sim: a discrete-event pipeline simulator in C++20. Build a line from sources, machines, buffers and sinks, run it, watch buffers fill "
                "and machines starve or break down; it finds the bottleneck and measures which fix gives the most throughput. The line shown is an illustration.", t)


def card_gujnorm(t):
    h = 214
    b = [corner(W, t, 70), lettering("gujnorm", 31, 62, 50, t["ink"], track=.5)[0],
         text(32, 94, "Indian-language AI misreads", 17, t["text"]), text(32, 117, "numbers. Half past nine, ₹1.5 lakh,", 17, t["text"]),
         text(32, 140, "₹1 crore. This fixes the text first,", 17, t["text"]), text(32, 163, "in 0.13 ms.", 17, t["text"]),
         text(400, 48, "Sentences misread out of 108, before → after", 16, t["muted"])]
    for i, (before, after) in enumerate([(59, 0), (55, 2), (56, 1)]):
        y = 80 + i * 38
        b += [text(400, y + 5, f"Voice {i + 1}", 16, t["text"]), rect(468, y - 6, 270 * before / 60, 12, t["plain"], rx=1)]
        b.append(f'<circle cx="474" cy="{y}" r="4" fill="{t["bg"]}"/>' if not after else rect(468, y - 6, max(12, 270 * after / 60), 12, t["accent"], rx=1))
        b.append(text(W - 32, y + 6, f"{before} → {after}", 18, t["ink"], 700, "end"))
    b.append(text(400, 192, "Blind listening test: 0 of 20 right before, 19 of 20 after.", 15, t["muted"]))
    return svg(W, h, "gujnorm: a Gujarati text normalizer for speech. Sarvam's Bulbul voices misread 59, 55 and 56 of 108 Gujarati sentences with numbers; "
               "after a 0.13 ms text normalizer, 0, 2 and 1. In a blind listening test, correct readings went from 0 of 20 to 19 of 20.", "".join(b), t)


# --- posts, datasets and the rest
def post(number, title, t):
    h = 146
    b = [corner(CW, t, 80), lettering(number, 24, 58, 42, t["accent"], track=.4)[0]]
    b += [text(25, 94 + i * 24, s, 17.5, t["ink"], 600) for i, s in enumerate(title)]
    return svg(CW, h, " ".join(title), "".join(b), t)


def dataset(number, name, what, t):
    h = 128
    b = [corner(CW, t, 80), lettering(number, 24, 56, 42, t["ink"], track=.4)[0],
         text(25, 86, name, 17.5, t["ink"], 600), text(25, 109, what, 15.5, t["muted"])]
    return svg(CW, h, f"{name}: {number} records. {what}.", "".join(b), t)


def listing(title, rows, t):
    h = 206
    b = [corner(CW, t, 80), lettering(title, 24, 54, 38, t["ink"], track=.4)[0]]
    for i, (a, c) in enumerate(rows):
        b += [text(25, 92 + i * 30, a, 16, t["accent"], 600), text(112, 92 + i * 30, c, 16, t["text"])]
    return svg(CW, h, f"{title.capitalize()}. " + " ".join(f"{a}: {c}." for a, c in rows), "".join(b), t)


def hindi(t):
    h, n, size = 268, 8, 176
    path, cover = glyph_grid("\u0905", os.environ.get("HINDI_FONT", "C:/Windows/Fonts/Nirmala.ttc"), n)
    x1, x2, y = 440, 668, 34
    c = size / n
    b = [lettering("TEACHING A", 30, 74, 50, t["ink"], track=.5)[0], lettering("DIFFUSION MODEL", 30, 126, 50, t["ink"], track=.5)[0],
         lettering("TO WRITE HINDI", 30, 178, 50, t["accent"], track=.5)[0],
         text(32, 216, "Small letters are the hard part.", 17, t["muted"]),
         rect(x1, y, size, size, t["soft"]), rect(x2, y, size, size, t["soft"]),
         f'<path transform="translate({x1} {y}) scale({size})" fill="{t["ink"]}" d="{path}"/>', arrow(x1 + size + 12, y + size / 2, x2 - 12, t["ink"])]
    for j in range(n):
        for i in range(n):
            if cover[j, i] > .02:
                b.append(f'<rect x="{x2 + i * c:.1f}" y="{y + j * c:.1f}" width="{c + .3:.1f}" height="{c + .3:.1f}" fill="{t["accent"]}" opacity="{cover[j, i]:.2f}"/>')
    b += [text(x1 + size / 2, y + size + 28, "the letter “a”", 16, t["muted"], anchor="middle"),
          text(x2 + size / 2, y + size + 28, "on an 8 × 8 grid", 16, t["muted"], anchor="middle")]
    return svg(W, h, "Teaching a diffusion model to write Hindi. The Devanagari letter a, sharp, and the same letter averaged onto an 8 by 8 grid, where it is hard to read.", "".join(b), t)


# ----------------------------------------------------------------- build
if __name__ == "__main__":
    data = counts()
    os.makedirs(OUT, exist_ok=True)
    save("banner", banner)
    save("tally", lambda t: tally(t, data))
    save("fixes", fixes)
    save("strip", strip)
    for key, label in LINKS:
        save(f"link-{key}", lambda t, s=label: link_button(s, t))
    for name, fn in [("laya", card_laya), ("sc", card_sc), ("yolo", card_yolo), ("lex", card_lex),
                     ("drdata", card_drdata), ("factory", card_factory), ("gujnorm", card_gujnorm)]:
        save(f"card-{name}", fn)
    for key, number, title in POSTS:
        save(f"post-{key}", lambda t, a=number, c=title: post(a, c, t))
    for key, number, name, what in DATASETS:
        save(f"data-{key}", lambda t, a=number, c=name, d=what: dataset(a, c, d, t))
    save("hindi", hindi)
    save("tools", lambda t: listing("WHAT I REACH FOR", TOOLS, t))
    save("away", lambda t: listing("AWAY FROM THE TERMINAL", AWAY, t))
    readme = os.path.join(ROOT, "README.md")
    with open(readme, encoding="utf-8", newline="") as f:
        old = f.read()
    new = re.sub(r"\*\*\d+ merged PRs across \d+ projects\*\*", f"**{data['merged']} merged PRs across {data['projects']} projects**", old)
    if new != old:
        with open(readme, "w", encoding="utf-8", newline="") as f:
            f.write(new)
    print("wrote", len(os.listdir(OUT)), "files,", data["merged"], "merged,", data["open"], "open")
