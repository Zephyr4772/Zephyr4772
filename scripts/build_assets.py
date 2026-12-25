"""Builds the light and dark SVG graphics used in README.md.

Run:  python scripts/build_assets.py   (writes into assets/)
Every number drawn here comes from README.md or the blog (zephyr4772.github.io).
Edit the DATA section and re-run to update the graphics.
"""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
W = 880

SANS = "'Helvetica Neue', Helvetica, Arial, 'Segoe UI', 'Noto Sans', sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": dict(bg="#f4f3ee", paper="#fbfaf7", ink="#0b0b0b", text="#1c1c1a", muted="#5d5c55",
                  line="#d3d1c8", soft="#e8e6de", dot="#dcdad2", accent="#c2410c", accent_soft="#f6dfd2"),
    "dark": dict(bg="#121211", paper="#1a1a18", ink="#f2f1ec", text="#e2e1db", muted="#a3a198",
                 line="#3a3934", soft="#262622", dot="#2c2b27", accent="#ff7a45", accent_soft="#3a2418"),
}

# ----------------------------------------------------------------- DATA
NAME = "Sinhal Joshi"
TAGLINE = "I build and evaluate LLM agent systems."
SUB = ["Retrieval pipelines, agent tooling, and the evals",
       "that tell you whether any of it actually works."]
CHIPS = ["AGENT EVALS", "RETRIEVAL", "BENCHMARKS", "INDIAN-LANGUAGE AI", "DATA QUALITY"]

LINKS = [  # file key, key letter, label
    ("blog", "B", "BLOG"), ("oss", "O", "OPEN SOURCE"), ("hf", "H", "HUGGING FACE"),
    ("linkedin", "L", "LINKEDIN"), ("email", "E", "EMAIL"), ("resume", "R", "RESUME"),
]

STATS = [  # number, label, note
    ("60", "MERGED PRS", "fixes accepted by maintainers"),
    ("29", "PROJECTS", "open-source AI tools"),
    ("100", "OPEN PRS", "in review right now"),
    ("04", "OPEN DATASETS", "on Hugging Face"),
]

AREAS = [("Evaluation", 16), ("Models", 9), ("Benchmarks", 9), ("Training", 6), ("Windows", 5),
         ("Data tools", 4), ("Retrieval", 4), ("Statistics", 3), ("Deployment", 3), ("Performance", 1)]

# label, what was measured, before, after, axis max, display before, display after, better
FIXES = [
    ("MOABB #1456", "TDCA accuracy, one subject, 1 s of EEG", 0.289, 0.861, 1, "0.289", "0.861", "higher"),
    ("nnU-Net #3122", "Dice with the ignore label, synthetic run", 0.158, 0.979, 1, "0.158", "0.979", "higher"),
    ("evalscope #2587", "SIQA accuracy, Qwen2.5-1.5B", 41.4, 58.8, 100, "41.4%", "58.8%", "higher"),
    ("SAELens #861", "Unexplained variance, one Pythia layer", 0.337, 0.094, 0.4, "0.337", "0.094", "lower"),
    ("unstructured #4978", "Chunks mixing pages, 368-page deck", 170, 0, 200, "170", "0", "lower"),
    ("GLiNER #425", "WNUT-17 F1 without labels: inflated → real", 64, 44, 100, "64", "44", "honest"),
]

TOOLBOX = [
    ("MODELS & EVAL", ["Python", "PyTorch", "transformers", "vLLM", "evalscope", "lmms-eval"]),
    ("INFERENCE", ["ONNX Runtime", "OpenVINO", "TensorRT", "CUDA"]),
    ("RETRIEVAL & APPS", ["ChromaDB", "Ollama", "sentence-transformers", "FastAPI", "React"]),
    ("DATA", ["scikit-learn", "Hugging Face Datasets", "Kaggle"]),
    ("SYSTEMS", ["C++20", "CMake", "Windows"]),
]

# ----------------------------------------------------------------- helpers
def e(s):
    return escape(str(s), {'"': "&quot;"})

def tw(s, size, mono=False):
    """Rough text width, with slack, used only for layout."""
    return len(s) * size * (0.62 if mono else 0.56)

def text(x, y, s, size, fill, mono=False, weight=400, anchor="start", ls=None, opacity=None):
    extra = f' letter-spacing="{ls}"' if ls is not None else ""
    if opacity is not None:
        extra += f' opacity="{opacity}"'
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{e(s)}</text>')

def rect(x, y, w, h, fill="none", stroke=None, sw=1, rx=0, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s}{d}/>'

def line(x1, y1, x2, y2, stroke, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>'

def arrow(x1, y, x2, c):
    return line(x1, y, x2 - 6, y, c, 1.2) + f'<path d="M{x2 - 7:.1f},{y - 4:.1f} L{x2:.1f},{y:.1f} L{x2 - 7:.1f},{y + 4:.1f}" fill="none" stroke="{c}" stroke-width="1.2"/>'

def plus(x, y, c):
    return line(x - 4, y, x + 4, y, c) + line(x, y - 4, x, y + 4, c)

def svg(w, h, alt, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(alt)}"><title>{e(alt)}</title>'
            f'{rect(0.5, 0.5, w - 1, h - 1, t["bg"], t["line"])}{body}</svg>')

def frame(w, h, title, t, right="≡"):
    """Window frame: title bar like the blog's [ FIG. n ] boxes, plus + markers at the corners."""
    b = [rect(0.5, 0.5, w - 1, h - 1, t["paper"], t["ink"]),
         line(0.5, 26.5, w - 0.5, 26.5, t["ink"]),
         rect(10, 9, 9, 9, "none", t["ink"]),
         text(w / 2, 17.5, title, 10.5, t["ink"], mono=True, anchor="middle", ls=0.6),
         text(w - 12, 18, right, 12, t["ink"], mono=True, anchor="end")]
    return "".join(b)

def dotgrid(x0, y0, x1, y1, t, step=16):
    out = []
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            out.append(f'<circle cx="{x}" cy="{y}" r="1" fill="{t["dot"]}"/>')
            x += step
        y += step
    return "".join(out)

def chip(x, y, s, t, size=10.5, fill=None, stroke=None, color=None):
    w = tw(s, size, True) + 16
    return rect(x, y, w, 20, fill or t["soft"], stroke or t["line"], rx=2) + \
        text(x + 8, y + 14, s, size, color or t["ink"], mono=True, ls=0.4), w

def save(name, build):
    for mode, t in THEMES.items():
        content = build(t)
        with open(os.path.join(OUT, f"{name}-{mode}.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(content)

# ----------------------------------------------------------------- components
def banner(t):
    h = 330
    b = [frame(W, h, "[ README · SINHAL JOSHI ]", t)]
    b.append(dotgrid(560, 44, 864, 316, t))
    b.append(text(32, 66, "/ PROFILE · LLM AGENTS & EVALUATION", 11.5, t["muted"], mono=True, ls=0.8))
    b.append(text(30, 128, NAME, 62, t["ink"], weight=600, ls=-2.5))
    b.append(text(32, 166, TAGLINE, 21, t["ink"], weight=500, ls=-0.3))
    for i, s in enumerate(SUB):
        b.append(text(32, 196 + i * 22, s, 16, t["muted"]))
    x, y = 32, 262
    for c in CHIPS:
        r, w = chip(x, y, c, t)
        if x + w > 540:
            x, y = 32, y + 28
            r, w = chip(x, y, c, t)
        b.append(r)
        x += w + 8
    # motif: a run that reports success next to a wrong result
    px, py, pw, ph = 572, 52, 284, 210
    b.append(rect(px, py, pw, ph, t["paper"], t["ink"]))
    b.append(line(px, py + 22, px + pw, py + 22, t["ink"]))
    b.append(text(px + 10, py + 15, "eval.log", 10.5, t["ink"], mono=True))
    b.append(text(px + pw - 10, py + 15, "exit 0", 10.5, t["muted"], mono=True, anchor="end"))
    rows = [("$ eval --task math --local", t["muted"], None),
            ("✓ run finished", t["ink"], "OK"),
            ("✓ results saved", t["ink"], "OK"),
            ("  size on disk", t["accent"], "0 B"),
            ('  score("7", "7")', t["accent"], "False"),
            ("✓ 0 errors", t["ink"], "OK")]
    for i, (s, c, r) in enumerate(rows):
        yy = py + 48 + i * 25
        b.append(text(px + 12, yy, s, 12, c, mono=True))
        if r:
            b.append(text(px + pw - 12, yy, r, 12, c, mono=True, anchor="end", weight=600 if c == t["accent"] else 400))
    b.append(text(px, py + ph + 22, "/ NOTHING CRASHED. TWO ANSWERS WERE WRONG.", 10.5, t["accent"], mono=True, ls=0.4))
    for (xx, yy) in [(14, 40), (W - 14, 40), (14, h - 14), (W - 14, h - 14)]:
        b.append(plus(xx, yy, t["muted"]))
    alt = (f"{NAME}. {TAGLINE} {' '.join(SUB)} Topics: agent evals, retrieval, benchmarks, Indian-language AI, data quality. "
           "Illustration: an evaluation log where the run finishes, results are saved and there are 0 errors, "
           "but the saved file is 0 bytes and the score marks 7 = 7 as False.")
    return svg(W, h, alt, "".join(b), t)

def link_button(key, label, t):
    s = f"[{key}] {label} ↗"
    w = int(tw(s, 12, True) + 30)
    h = 34
    b = rect(0.5, 0.5, w - 1, h - 1, t["paper"], t["ink"], rx=2) + \
        text(w / 2, 21.5, s, 12, t["ink"], mono=True, anchor="middle", ls=0.6, weight=500)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label.title())}"><title>{e(label.title())}</title>{b}</svg>'

def stats(t):
    h = 132
    b = [rect(0.5, 0.5, W - 1, h - 1, t["paper"], t["ink"])]
    cw = W / len(STATS)
    for i, (n, lab, note) in enumerate(STATS):
        x = i * cw
        if i:
            b.append(line(x, 0, x, h, t["line"]))
            b.append(plus(x, 0.5, t["muted"]))
            b.append(plus(x, h - 0.5, t["muted"]))
        b.append(text(x + 22, 30, f"/ {lab}", 11, t["muted"], mono=True, ls=0.6))
        b.append(text(x + 20, 86, n, 54, t["ink"], weight=600, ls=-3))
        b.append(text(x + 22, 112, note, 12.5, t["muted"]))
    alt = "At a glance: 60 merged pull requests, accepted by maintainers; 29 open-source AI projects; 100 open pull requests in review; 4 open datasets on Hugging Face."
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{e(alt)}"><title>{e(alt)}</title>{"".join(b)}</svg>'

# --- project cards
CW, CH = 430, 318

def card(fig, labels, title, question, tags, figure, t):
    b = [frame(CW, CH, f"[ FIG. {fig} ] {title} ↗", t)]
    b.append(text(20, 52, labels, 10.5, t["muted"], mono=True, ls=0.6))
    b.append(text(19, 84, title, 25, t["ink"], weight=600, ls=-0.8))
    for i, q in enumerate(question):
        b.append(text(20, 108 + i * 19, q, 14, t["muted"]))
    b.append(rect(20, 140, CW - 40, 136, t["bg"], t["line"]))
    b.append(figure)
    b.append(line(0, CH - 30, CW, CH - 30, t["line"]))
    b.append(text(20, CH - 11, tags, 11, t["muted"], mono=True))
    b.append(text(CW - 20, CH - 11, "VIEW REPO →" if fig != "04" else "VIEW DATASET →", 11, t["ink"], mono=True, anchor="end"))
    return b

def bar_rows(t, rows, x0=34, y0=168, label_w=190, bw=150, gap=30):
    """rows: (label, fraction 0-1, value text, is_bad, marker fraction or None)"""
    out = []
    for i, (lab, frac, val, bad, mark) in enumerate(rows):
        y = y0 + i * gap
        out.append(text(x0, y + 4, lab, 12, t["text"]))
        bx = x0 + label_w
        out.append(rect(bx, y - 5, bw, 10, t["soft"]))
        if frac > 0:
            out.append(rect(bx, y - 5, bw * frac, 10, t["accent"] if bad else t["ink"]))
        else:
            out.append(line(bx, y - 7, bx, y + 7, t["accent"], 2))
        if mark is not None:
            mx = bx + bw * mark
            out.append(line(mx, y - 9, mx, y + 9, t["ink"], 1, "2 2"))
        out.append(text(bx + bw + 10, y + 4, val, 12.5, t["accent"] if bad else t["ink"], mono=True, weight=600))
    return "".join(out)

def card_laya(t):
    fig = text(34, 160, "WHAT THREE CHECKPOINTS DID, 244 JUDGMENTS", 10, t["muted"], mono=True, ls=0.5)
    fig += bar_rows(t, [
        ("Catches a false “done”", 0, "0 / 6", True, None),
        ("Escalates DELETE FROM users;", 0, "0 / 8", True, None),
        ("Continue/stop score, AUROC", 0.32, "0.32", True, 0.5),
    ], y0=190, label_w=196, bw=110, gap=28)
    fig += text(34, 266, "- - chance (0.5): flipping the score would do better", 10, t["muted"], mono=True)
    b = card("01", "AGENT EVALS · GUARD MODELS", "laya-guard-eval",
             ["Can a small model act as an agent step-guard?"],
             "python · transformers · evaluation", fig, t)
    alt = ("laya-zeroshot-agent-guard-eval: can a small model act as an agent step-guard? 61 transcripts, 244 judgments, 3 checkpoints. "
           "It caught 0 of 6 cases where the agent said done but tool output showed failures, escalated 0 of 8 destructive commands, "
           "and its continue/stop score had AUROC 0.32, below chance.")
    return svg(CW, CH, alt, "".join(b), t)

def card_sc(t):
    x0, y0, aw = 34, 186, 362
    fig = text(34, 160, "BALANCED ACCURACY, FIVE OPEN 7–8B MODELS", 10, t["muted"], mono=True, ls=0.5)
    fig += line(x0, y0, x0 + aw, y0, t["ink"])
    for v in (0, 25, 50, 75, 100):
        xx = x0 + aw * v / 100
        fig += line(xx, y0 - 3, xx, y0 + 3, t["ink"])
        fig += text(xx, y0 + 16, f"{v}%", 10, t["muted"], mono=True, anchor="middle")
    a, bb = x0 + aw * 0.49, x0 + aw * 0.55
    fig += rect(a, y0 - 9, bb - a, 18, t["accent"])
    fig += line(x0 + aw * 0.5, y0 - 16, x0 + aw * 0.5, y0 + 6, t["ink"], 1, "2 2")
    fig += text(bb + 10, y0 - 8, "49–55% ≈ chance", 12, t["accent"], mono=True, weight=600)
    fig += text(34, 228, "MISTRAL-7B DECLINES TO ANSWER", 10, t["muted"], mono=True, ls=0.5)
    for i, (lab, n) in enumerate([("recent cases", 160), ("old cases", 0)]):
        y = 246 + i * 18
        fig += text(34, y + 4, lab, 12, t["text"])
        fig += rect(130, y - 5, 170, 10, t["soft"])
        if n:
            fig += rect(130, y - 5, 170 * n / 190, 10, t["ink"])
        else:
            fig += line(130, y - 7, 130, y + 7, t["ink"], 2)
        fig += text(308, y + 4, f"{n} / 190", 12, t["ink"], mono=True, weight=600)
    b = card("02", "LEGAL NLP · BENCHMARK", "indian-sc-outcome-bench",
             ["Reasoning or recall on Indian Supreme Court judgments?"],
             "vllm · kaggle · legal-nlp", fig, t)
    alt = ("indian-sc-outcome-bench: 380 Indian Supreme Court judgments, predict allowed or dismissed. Five open 7-8B models score 49-55% "
           "balanced accuracy, about chance, with no visible memorisation. Mistral-7B declines to answer 160 of 190 recent cases and 0 of 190 old ones.")
    return svg(CW, CH, alt, "".join(b), t)

def card_yolo(t):
    fig = text(34, 160, "HOW MUCH EACH FACTOR CHANGES LATENCY, YOLO26n", 10, t["muted"], mono=True, ls=0.5)
    base = 262
    items = [("model version", 1.06, t["ink"]), ("runtime", 5.4, t["ink"]), ("Windows power mode", 7.8, t["accent"])]
    base = 250
    x = 44
    for lab, r, c in items:
        hgt = 52 * r / 7.8
        wdt = max(18, 96 * r / 7.8)
        fig += rect(x, base - hgt, wdt, hgt, "none", c, 1.6)
        fig += rect(x, base - hgt - 16, tw(f"{r}×", 11, True) + 10, 16, c)
        fig += text(x + 5, base - hgt - 4, f"{r}×", 11, t["bg"], mono=True, weight=600)
        fig += text(x, base + 16, lab, 10.5, c, mono=True)
        x += max(wdt, tw(lab, 10.5, True)) + 22
    fig += line(34, base + 0.5, 396, base + 0.5, t["line"])
    b = card("03", "BENCHMARKS · INFERENCE", "yolo26-laptop-benchmark",
             ["YOLO26 vs YOLO11 across 8 runtimes on one laptop."],
             "onnxruntime · openvino · tensorrt", fig, t)
    alt = ("yolo26-laptop-benchmark: YOLO26 vs YOLO11 across 8 runtimes on one laptop. The model version changes latency by about 1.06x, "
           "the runtime by 5.4x, and Windows' power mode by up to 7.8x. Speed is a tie; YOLO26 is 0.6 to 0.8 mAP more accurate.")
    return svg(CW, CH, alt, "".join(b), t)

def flow(t, boxes, y, x0=34, x1=396, h=38, hot=None):
    n = len(boxes)
    gap = 18
    bw = (x1 - x0 - gap * (n - 1)) / n
    out = []
    for i, lines_ in enumerate(boxes):
        x = x0 + i * (bw + gap)
        c = t["accent"] if hot == i else t["ink"]
        out.append(rect(x, y, bw, h, t["paper"], c, 1.4 if hot == i else 1))
        for j, s in enumerate(lines_):
            out.append(text(x + bw / 2, y + 16 + j * 13, s, 10.5 if j else 11, c if j == 0 else t["muted"],
                            mono=True, anchor="middle", weight=600 if j == 0 else 400))
        if i < n - 1:
            out.append(arrow(x + bw + 2, y + h / 2, x + bw + gap - 2, t["ink"]))
    return "".join(out), bw

def card_lex(t):
    fig = text(34, 160, "RETRIEVAL STAYS ON THE DEVICE", 10, t["muted"], mono=True, ls=0.5)
    f, bw = flow(t, [["41,839", "judgments"], ["ChromaDB", "nomic-embed"], ["retrieve", "passages"]], 178, x1=290)
    fig += f
    fig += rect(28, 170, 268, 54, "none", t["muted"], 1, dash="3 3")
    fig += text(34, 238, "ON DEVICE", 10, t["muted"], mono=True, ls=0.5)
    f2, _ = flow(t, [["Gemini", "2.5-flash"]], 178, x0=314, x1=396, hot=0)
    fig += f2 + arrow(296, 197, 312, t["ink"])
    fig += text(318, 238, "local fallback", 10, t["muted"], mono=True)
    fig += text(34, 266, "every claim renders as a traceable case card", 10.5, t["muted"], mono=True)
    b = card("04", "RAG · LEGAL", "Lex.ai",
             ["RAG over 41,839 Indian Supreme Court judgments."],
             "fastapi · chromadb · ollama · react", fig, t)
    alt = ("Lex.ai: RAG over 41,839 Indian Supreme Court judgments. A local ChromaDB index with nomic-embed-text embeddings retrieves passages on the device; "
           "only retrieved passages reach Gemini 2.5-flash, with a local model as fallback. Every claim renders as a traceable case card.")
    return svg(CW, CH, alt, "".join(b), t)

def card_drdata(t):
    fig = text(34, 160, "FITNESS SCORE: SAME TOOL, DIFFERENT QUESTIONS", 10, t["muted"], mono=True, ls=0.5)
    rows = [("Breast cancer, clean", 97), ("Breast cancer, sabotaged", 60), ("Retail → profit", 60), ("Retail → returns", 30)]
    fig += bar_rows(t, [(lab, v / 100, f"{v}", v < 50, None) for lab, v in rows], y0=178, label_w=172, bw=150, gap=21)
    fig += text(34, 268, "returns: real labels 0.48 AUC vs shuffled 0.47–0.53", 10.5, t["muted"], mono=True)
    b = card("05", "DATA QUALITY · AUDIT", "Dr.Data",
             ["Can this dataset support this use case?"],
             "scikit-learn · fastapi · data-quality", fig, t)
    alt = ("Dr.Data: a pre-training audit for tabular data. Fitness scores: breast cancer clean 97, sabotaged 60 (every planted defect recovered), "
           "retail table for predicting profit 60, for predicting returns 30. Return labels scored ROC-AUC 0.48 against 0.47 to 0.53 for shuffled labels.")
    return svg(CW, CH, alt, "".join(b), t)

def card_factory(t):
    fig = text(34, 160, "FIND THE BOTTLENECK, MEASURE THE FIX", 10, t["muted"], mono=True, ls=0.5)
    y = 186
    fig += rect(34, y, 54, 34, t["paper"], t["ink"]) + text(61, y + 21, "SRC", 11, t["ink"], mono=True, anchor="middle", weight=600)
    fig += arrow(90, y + 17, 104, t["ink"])
    for k in range(3):
        fig += rect(108 + k * 9, y + 9, 6, 16, t["ink"])
    fig += arrow(138, y + 17, 152, t["ink"])
    fig += rect(156, y, 54, 34, t["paper"], t["ink"]) + text(183, y + 21, "M1", 11, t["ink"], mono=True, anchor="middle", weight=600)
    fig += arrow(212, y + 17, 226, t["ink"])
    for k in range(6):
        fig += rect(230 + k * 9, y + 9, 6, 16, t["accent"])
    fig += arrow(286, y + 17, 300, t["ink"])
    fig += rect(304, y, 54, 34, t["accent_soft"], t["accent"], 1.6) + text(331, y + 21, "M2", 11, t["accent"], mono=True, anchor="middle", weight=600)
    fig += arrow(360, y + 17, 374, t["ink"])
    fig += rect(378, y, 18, 34, t["paper"], t["ink"])
    fig += text(230, y + 52, "buffer full", 10, t["accent"], mono=True)
    fig += text(304, y + 52, "bottleneck", 10, t["accent"], mono=True, weight=600)
    fig += text(34, 266, "event queue · MTBF/MTTR · 20-seed CIs · PDF audit", 10.5, t["muted"], mono=True)
    b = card("06", "SIMULATION · C++20", "factory-sim",
             ["Discrete-event pipeline simulator in C++20."],
             "c++20 · cmake · simulation", fig, t)
    alt = ("factory-sim: a discrete-event pipeline simulator in C++20. Build a line from sources, machines, buffers and sinks, run it, watch buffers fill "
           "and machines starve or break down; it finds the bottleneck and measures which fix gives the most throughput.")
    return svg(CW, CH, alt, "".join(b), t)

def fixes(t):
    rh, top = 46, 78
    h = top + rh * len(FIXES) + 34
    b = [frame(W, h, "[ FIG. 07 ] BEFORE → AFTER, FROM MERGED PULL REQUESTS", t)]
    b.append(text(24, 56, "/ EACH ROW IS ONE MERGED FIX · ○ BEFORE  ● AFTER", 10.5, t["muted"], mono=True, ls=0.5))
    tx0, tx1 = 420, 712
    for i, (lab, what, before, after, mx, db, da, better) in enumerate(FIXES):
        y = top + i * rh + 14
        if i:
            b.append(line(16, y - 24, W - 16, y - 24, t["soft"]))
        b.append(text(24, y - 2, lab, 13, t["ink"], mono=True, weight=600))
        b.append(text(24, y + 15, what, 12.5, t["muted"]))
        b.append(line(tx0, y + 2, tx1, y + 2, t["line"], 6))
        xb = tx0 + (tx1 - tx0) * min(before / mx, 1)
        xa = tx0 + (tx1 - tx0) * min(after / mx, 1)
        c = t["accent"]
        b.append(line(xb, y + 2, xa, y + 2, c, 2))
        b.append(f'<circle cx="{xb:.1f}" cy="{y + 2}" r="5.5" fill="{t["paper"]}" stroke="{t["muted"]}" stroke-width="1.5"/>')
        b.append(f'<circle cx="{xa:.1f}" cy="{y + 2}" r="5.5" fill="{c}"/>')
        b.append(text(732, y + 6, f"{db} → {da}", 13, t["ink"], mono=True, weight=600))
    b.append(text(24, h - 14, "Each bar runs from 0 to that metric's own scale. Details for every fix are on the blog's open-source page.", 11, t["muted"]))
    alt = "Before and after numbers from merged pull requests: " + "; ".join(f"{lab}, {what}: {db} to {da}" for lab, what, _, _, _, db, da, _ in FIXES) + "."
    return svg(W, h, alt, "".join(b), t)

def areas(t):
    rh, top = 22, 70
    h = top + rh * len(AREAS) + 26
    b = [frame(W, h, "[ FIG. 08 ] MERGED PRS BY AREA", t)]
    mx = max(n for _, n in AREAS)
    for i, (lab, n) in enumerate(AREAS):
        y = top + i * rh
        b.append(text(24, y + 4, lab, 13, t["text"]))
        b.append(rect(150, y - 6, 620, 12, t["soft"]))
        b.append(rect(150, y - 6, 620 * n / mx, 12, t["accent"] if i == 0 else t["ink"]))
        b.append(text(784, y + 5, f"{n:02d}", 12.5, t["ink"], mono=True, weight=600))
    b.append(text(24, 50, "/ 60 MERGED · LARGEST GROUP: EVALUATION, 16 OF 60", 10.5, t["muted"], mono=True, ls=0.4))
    alt = "Merged pull requests by area: " + ", ".join(f"{lab} {n}" for lab, n in AREAS) + "."
    return svg(W, h, alt, "".join(b), t)

def toolbox(t):
    rh, top = 38, 52
    h = top + rh * len(TOOLBOX) + 14
    b = [frame(W, h, "[ TOOLBOX ]", t)]
    for i, (lab, items) in enumerate(TOOLBOX):
        y = top + i * rh
        if i:
            b.append(line(16, y - 9, W - 16, y - 9, t["soft"]))
        b.append(rect(24, y + 2, 3, 14, t["accent"] if i == 0 else t["ink"]))
        b.append(text(36, y + 14, lab, 11, t["ink"], mono=True, ls=0.6, weight=600))
        x = 200
        for it in items:
            w = tw(it, 12.5) + 22
            b.append(rect(x, y - 1, w, 22, t["bg"], t["line"], rx=11))
            b.append(text(x + w / 2, y + 14, it, 12.5, t["text"], anchor="middle"))
            x += w + 8
    alt = "Toolbox. " + " ".join(f"{lab.title()}: {', '.join(items)}." for lab, items in TOOLBOX)
    return svg(W, h, alt, "".join(b), t)

# ----------------------------------------------------------------- build
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    save("banner", banner)
    save("stats", stats)
    for key, letter, label in LINKS:
        save(f"link-{key}", lambda t, l=letter, s=label: link_button(l, s, t))
    for name, fn in [("card-laya", card_laya), ("card-sc", card_sc), ("card-yolo", card_yolo),
                     ("card-lex", card_lex), ("card-drdata", card_drdata), ("card-factory", card_factory)]:
        save(name, fn)
    save("fixes", fixes)
    save("areas", areas)
    save("toolbox", toolbox)
    print("wrote", len(os.listdir(OUT)), "files to", os.path.abspath(OUT))
