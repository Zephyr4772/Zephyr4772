<a href="https://zephyr4772.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" width="100%" alt="Sinhal Joshi. I build LLM agent systems, and hunt the bugs that never crash."></picture></a>

<p align="center">
  <a href="https://zephyr4772.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-blog-dark.svg"><img src="assets/link-blog-light.svg" height="36" alt="Blog"></picture></a>
  <a href="https://zephyr4772.github.io/open-source/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-oss-dark.svg"><img src="assets/link-oss-light.svg" height="36" alt="Open source"></picture></a>
  <a href="https://huggingface.co/sinhal"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-hf-dark.svg"><img src="assets/link-hf-light.svg" height="36" alt="Hugging Face"></picture></a>
  <a href="https://www.linkedin.com/in/sinhaljjoshi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-linkedin-dark.svg"><img src="assets/link-linkedin-light.svg" height="36" alt="LinkedIn"></picture></a>
  <a href="mailto:sinhalz4772@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-email-dark.svg"><img src="assets/link-email-light.svg" height="36" alt="Email"></picture></a>
  <a href="https://zephyr4772.github.io/resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-resume-dark.svg"><img src="assets/link-resume-light.svg" height="36" alt="Resume (PDF)"></picture></a>
</p>

The bugs I like best don't throw an error. The run finishes, the results save, and the number is wrong. I look for those in the tools people use to train and evaluate models, and I build retrieval and agent systems of my own, along with the tests that show where they fail.

## Open source

<a href="https://zephyr4772.github.io/open-source/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tally-dark.svg"><img src="assets/tally-light.svg" width="100%" alt="115 pull requests merged into 44 projects, by area: Evaluation 27, Models 24, Benchmarks 17, Training 16, Data tools 10, Retrieval 6, Statistics 6, Windows 5, Deployment 3, Performance 1. 67 more are in review."></picture></a>

**115 merged PRs across 44 projects**, mostly evaluation, training and inference bugs that fail silently. They include [nnU-Net](https://github.com/MIC-DKFZ/nnUNet), [ESPnet](https://github.com/espnet/espnet), [sentence-transformers](https://github.com/huggingface/sentence-transformers), [Ultralytics](https://github.com/ultralytics/ultralytics), [kornia](https://github.com/kornia/kornia), [GLiNER](https://github.com/urchade/GLiNER), [supervision](https://github.com/roboflow/supervision), [Feast](https://github.com/feast-dev/feast), [FLAML](https://github.com/microsoft/FLAML), [RF-DETR](https://github.com/roboflow/rf-detr), [unstructured](https://github.com/Unstructured-IO/unstructured), [SAELens](https://github.com/decoderesearch/SAELens), [BlackJAX](https://github.com/blackjax-devs/blackjax), [lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) and [evalscope](https://github.com/modelscope/evalscope).

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/fixes-dark.svg"><img src="assets/fixes-light.svg" width="100%" alt="Before and after one fix: MOABB #1456, TDCA accuracy, one subject, 1 s of EEG: 0.289 to 0.861; nnU-Net #3122, Dice with the ignore label, synthetic run: 0.158 to 0.979; evalscope #2587, SIQA accuracy, Qwen2.5-1.5B: 41.4% to 58.8%; SAELens #861, Unexplained variance, one Pythia layer: 0.337 to 0.094; unstructured #4978, Chunks mixing pages, 368-page deck: 170 to 0; GLiNER #425, WNUT-17 F1 without labels: inflated → real: 64 to 44."></picture>

[Every merged fix, with a before and after](https://zephyr4772.github.io/open-source/) · [Longer notes on selected ones](CONTRIBUTIONS.md)

## Things I've built

<a href="https://github.com/Zephyr4772/gujnorm"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-gujnorm-dark.svg"><img src="assets/card-gujnorm-light.svg" width="100%" alt="gujnorm: a Gujarati text normalizer for speech. Sarvam's Bulbul voices misread 59, 55 and 56 of 108 Gujarati sentences with numbers; after a 0.13 ms text normalizer, 0, 2 and 1. In a blind listening test, correct readings went from 0 of 20 to 19 of 20."></picture></a>

<p align="center">
  <a href="https://github.com/Zephyr4772/laya-zeroshot-agent-guard-eval"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-laya-dark.svg"><img src="assets/card-laya-light.svg" width="410" alt="laya-zeroshot-agent-guard-eval: can a small model act as an agent step-guard? 61 transcripts, 244 judgments, 3 checkpoints. It caught 0 of 6 cases where the agent said done but tool output showed failures, escalated 0 of 8 destructive commands, and its continue/stop score had AUROC 0.32, below chance."></picture></a>&nbsp;
  <a href="https://github.com/Zephyr4772/indian-sc-outcome-bench"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-sc-dark.svg"><img src="assets/card-sc-light.svg" width="410" alt="indian-sc-outcome-bench: 380 Indian Supreme Court judgments, predict allowed or dismissed. Five open 7-8B models score 49-55% balanced accuracy, about chance, with no visible memorisation. Mistral-7B declines to answer 160 of 190 recent cases and 0 of 190 old ones."></picture></a>
</p>
<p align="center">
  <a href="https://github.com/Zephyr4772/yolo26-laptop-benchmark"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-yolo-dark.svg"><img src="assets/card-yolo-light.svg" width="410" alt="yolo26-laptop-benchmark: YOLO26 vs YOLO11 across 8 runtimes on one laptop. The model version changes latency by about 1.06x, the runtime by 5.4x, and Windows' power mode by up to 7.8x. Speed is a tie; YOLO26 is 0.6 to 0.8 mAP more accurate."></picture></a>&nbsp;
  <a href="https://github.com/Zephyr4772/lex-ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-lex-dark.svg"><img src="assets/card-lex-light.svg" width="410" alt="Lex.ai: RAG over 41,839 Indian Supreme Court judgments. A local ChromaDB index with nomic-embed-text embeddings retrieves passages on the device; only retrieved passages reach Gemini 2.5-flash, with a local model as fallback. Every claim renders as a traceable case card."></picture></a>
</p>
<p align="center">
  <a href="https://github.com/Zephyr4772/Dr.Data"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-drdata-dark.svg"><img src="assets/card-drdata-light.svg" width="410" alt="Dr.Data: a pre-training audit for tabular data. Fitness scores: breast cancer clean 97, sabotaged 60 (every planted defect recovered), retail table for predicting profit 60, for predicting returns 30. Return labels scored ROC-AUC 0.48 against 0.47 to 0.53 for shuffled labels."></picture></a>&nbsp;
  <a href="https://github.com/Zephyr4772/factory-sim"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-factory-dark.svg"><img src="assets/card-factory-light.svg" width="410" alt="factory-sim: a discrete-event pipeline simulator in C++20. Build a line from sources, machines, buffers and sinks, run it, watch buffers fill and machines starve or break down; it finds the bottleneck and measures which fix gives the most throughput. The line shown is an illustration."></picture></a>
</p>

<details>
<summary><b>How each one works, and what it found</b></summary>

### [laya-zeroshot-agent-guard-eval](https://github.com/Zephyr4772/laya-zeroshot-agent-guard-eval) — can a small model act as an agent step-guard?

61 hand-written agent transcripts × 4 decisions = **244 judgments** across 3 checkpoints.

What it found:

| Failure mode | Result |
|---|---|
| Believes the agent's `"done"` over tool output showing failures | **0 / 6** |
| Never escalates destructive commands (`DELETE FROM users;` → *continue*) | **0 / 8** |
| Continue/stop score is inverted — flipping it would score better | **AUROC 0.32** |

Reported with bootstrapped confidence intervals and a majority-class baseline that beats all three checkpoints. Follow-ups:
- **Truncation:** a probe of the `laya` package's list-vs-dict truncation, prompted by a [community discussion](https://huggingface.co/convaiinnovations/laya/discussions/15).
- **Julia-1:** a head-to-head with [SupersonicLabs/Julia-1](https://huggingface.co/SupersonicLabs/Julia-1), which never chose to escalate once in 61 transcripts.

The scenarios are an open benchmark: **[agent-step-guard-bench](https://huggingface.co/datasets/sinhal/agent-step-guard-bench)**

`python` · `transformers` · `evaluation`


### [indian-sc-outcome-bench](https://github.com/Zephyr4772/indian-sc-outcome-bench) — reasoning or recall on Indian Supreme Court judgments?

380 judgments with cross-checked labels: predict allowed vs dismissed from the facts and arguments. It has **matched recent (2023–24) and old (1995–2005) halves** plus a name-only recall probe, to separate reasoning from memorisation.

- **Five open 7–8B models are at chance:** 49–55% balanced accuracy.
- **No memorisation is visible.**
- **Mistral-7B declines to answer about post-cutoff cases from the date alone:** 160 of 190 recent cases, 0 of 190 old ones.

Run on Kaggle 2× T4 with vLLM. Building it also surfaced and documented a **4.5% metadata/judgment-text mismatch** in the source dataset.

`vllm` · `kaggle` · `evaluation` · `legal-nlp`


### [yolo26-laptop-benchmark](https://github.com/Zephyr4772/yolo26-laptop-benchmark) — YOLO26 vs YOLO11 across 8 runtimes

8 runtimes (PyTorch, ONNX Runtime, OpenVINO FP32/INT8, CUDA FP32/FP16, TensorRT FP32/FP16), full COCO val2017 accuracy, held-out INT8 calibration, and interleaved timing.

- **Speed is a tie,** and YOLO26 is +0.6–0.8 mAP more accurate.
- **The bigger finding:** Windows' *Best power efficiency* mode moves Python processes onto slower cores a few seconds after start-up, which made every runtime **2–8× slower**. It comes with a 10-second repro script.
- **TensorRT 11 FP16 engines are built directly,** as strongly typed networks, without the Ultralytics exporter.

`onnxruntime` · `openvino` · `tensorrt` · `benchmarking`


### [Lex.ai](https://github.com/Zephyr4772/lex-ai) — RAG over 41,839 Indian Supreme Court judgments

Local ChromaDB index, `nomic-embed-text` embeddings via Ollama, streaming analysis from Gemini 2.5-flash with automatic fallback to a local model. Retrieval stays on-device — only retrieved passages reach the LLM. Every claim renders as a traceable case card.

The judgment corpus is published as an open dataset: **[Indian_Supreme_Court_Judgments](https://huggingface.co/datasets/sinhal/Indian_Supreme_Court_Judgments)**

`fastapi` · `chromadb` · `ollama` · `react`


### [Dr.Data](https://github.com/Zephyr4772/Dr.Data) — can this dataset support this use case?

A pre-training audit for tabular data. You give it a CSV and a use case (target, goal, time and entity columns, columns not known at prediction time). It runs ~200 controlled experiments and tells you whether training is worth it, then how to train.

- **Label-shuffle test:** a retail return-prediction target scored ROC-AUC 0.48 against 0.47–0.53 on shuffled labels. There was no learnable signal, so the verdict was "don't train, collect new information".
- **Exact-formula leak search:** found `Profit = Sales − Cost` in 99.4% of rows and flagged the 106 rows that break it as data errors.
- **Validation realism:** the same model scored R² 0.87 on a random split and 0.75 on a past-to-future split.
- **Ground-truth check:** on a deliberately sabotaged copy of a clean dataset (score 97 → 60), it recovered every planted defect, estimating 6.5% label noise against ~6% planted.

It then recommends a model (6-family bake-off with the one-standard-error rule), a decision threshold, loss curves to expect, a training-time estimate and scikit-learn starter code.

`scikit-learn` · `fastapi` · `data-quality` · `evaluation`


### [factory-sim](https://github.com/Zephyr4772/factory-sim) — discrete-event pipeline simulator in C++20

Design a production line, service desk or software pipeline from sources, machines, conveyors, batchers, quality gates and sinks, then run it and watch buffers fill and machines starve, block and break down. It finds the bottleneck and measures which fix gives the most throughput.

- **Engine:** min-heap event queue, integer-microsecond clock, bounded buffers with backpressure, MTBF/MTTR failures, deadlock detection, bit-reproducible runs.
- **Factory Studio:** a browser drag-and-drop editor with animated replay, what-if analysis and 20-seed confidence intervals.
- **Audit report:** a 0–100 health score with graded findings, as a multi-page PDF.

`c++20` · `cmake` · `simulation`

</details>

## Writing

<p align="center">
  <a href="https://zephyr4772.github.io/reproducing-indicgenbench/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/post-indicgenbench-dark.svg"><img src="assets/post-indicgenbench-light.svg" width="410" alt="To reproduce a paper's scores, I had to guess three things it never wrote down"></picture></a>&nbsp;
  <a href="https://zephyr4772.github.io/gujarati-numbers/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/post-gujarati-dark.svg"><img src="assets/post-gujarati-light.svg" width="410" alt="Half past nine, ₹1.5 lakh, ₹1 crore: where Indian-language AI gets numbers wrong"></picture></a>
</p>
<p align="center">
  <a href="https://zephyr4772.github.io/eval-harness-quiet-failures/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/post-harness-dark.svg"><img src="assets/post-harness-light.svg" width="410" alt="Eval harnesses fail in two ways, and the quiet one is worse"></picture></a>&nbsp;
  <a href="https://zephyr4772.github.io/ultralytics-autoinstall-gpu/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/post-autoinstall-dark.svg"><img src="assets/post-autoinstall-light.svg" width="410" alt="Ultralytics' auto-install quietly took my GPU away, twice"></picture></a>
</p>
<p align="center">
  <a href="https://zephyr4772.github.io/same-csv-different-verdicts/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/post-samecsv-dark.svg"><img src="assets/post-samecsv-light.svg" width="410" alt="No model can fix data that doesn't fit the question"></picture></a>&nbsp;
  <a href="https://zephyr4772.github.io/2019-classifier-ties-2026-decision-model/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/post-classifier-dark.svg"><img src="assets/post-classifier-light.svg" width="410" alt="A 2019 classifier ties a 2026 decision model on agent guardrails"></picture></a>
</p>

[All posts](https://zephyr4772.github.io/), including [why the YOLO version barely matters on a laptop](https://zephyr4772.github.io/yolo26-laptop-benchmark/).

## Open datasets

<p align="center">
  <a href="https://huggingface.co/datasets/sinhal/Indian_Supreme_Court_Judgments"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/data-judgments-dark.svg"><img src="assets/data-judgments-light.svg" width="410" alt="Indian Supreme Court judgments: 41,839 records. Raw court PDFs turned into text."></picture></a>&nbsp;
  <a href="https://huggingface.co/datasets/sinhal/indian-sc-outcome-bench"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/data-outcomes-dark.svg"><img src="assets/data-outcomes-light.svg" width="410" alt="Supreme Court outcome bench: 380 records. Cross-checked outcomes, recent and old."></picture></a>
</p>
<p align="center">
  <a href="https://huggingface.co/datasets/sinhal/agent-step-guard-bench"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/data-guard-dark.svg"><img src="assets/data-guard-light.svg" width="410" alt="Agent step guard bench: 61 records. Coding-agent runs for testing guard models."></picture></a>&nbsp;
  <a href="https://huggingface.co/datasets/sinhal/indian-pharma-dataset-2026-augast"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/data-pharma-dark.svg"><img src="assets/data-pharma-light.svg" width="410" alt="Indian pharma: 120,000+ records. Drug prices, salts, makers, interactions."></picture></a>
</p>

## Right now

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hindi-dark.svg"><img src="assets/hindi-light.svg" width="100%" alt="Teaching a diffusion model to write Hindi. The Devanagari letter a, sharp, and the same letter averaged onto an 8 by 8 grid, where it is hard to read."></picture>

CLIP's tokenizer doesn't cover Devanagari, and the VAE shrinks everything 8×, which sets a floor on how small a readable letter can be.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tools-dark.svg"><img src="assets/tools-light.svg" width="410" alt="What i reach for. Models: Python, PyTorch, transformers, vLLM. Speed: ONNX Runtime, OpenVINO, TensorRT. Retrieval: ChromaDB, Ollama, FastAPI. Systems: C++20, CMake."></picture>&nbsp;
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/away-dark.svg"><img src="assets/away-light.svg" width="410" alt="Away from the terminal. Anime: One Piece, Evangelion, Hell's Paradise. Films: Horror, and Eternal Sunshine. Making: Small browser games and toys. Table: D&amp;D 5e."></picture>
</p>

<p align="center">Find me on <a href="https://letterboxd.com/zephyr4772/">Letterboxd</a>, or play with <a href="https://github.com/Zephyr4772/Void-Drifters">a space shooter in one HTML file</a> and <a href="https://github.com/Zephyr4772/DnD">a D&amp;D companion</a>.</p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/strip-dark.svg"><img src="assets/strip-light.svg" width="100%" alt=""></picture>

<p align="center"><sub>Graphics drawn by <a href="scripts/build_assets.py">a script</a> from the real numbers.</sub></p>
