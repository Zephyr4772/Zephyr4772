<p>
<a href="https://zephyr4772.github.io">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" width="100%" alt="Sinhal Joshi. I build and evaluate LLM agent systems. Retrieval pipelines, agent tooling, and the evals that tell you whether any of it actually works. Topics: agent evals, retrieval, benchmarks, Indian-language AI, data quality. Illustration: an evaluation log where the run finishes, results are saved and there are 0 errors, but the saved file is 0 bytes and the score marks 7 = 7 as False."></picture>
</a>
</p>

<p align="center">
  <a href="https://zephyr4772.github.io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-blog-dark.svg"><img src="assets/link-blog-light.svg" height="34" alt="Blog"></picture></a>
  <a href="https://zephyr4772.github.io/open-source/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-oss-dark.svg"><img src="assets/link-oss-light.svg" height="34" alt="Open source"></picture></a>
  <a href="https://huggingface.co/sinhal"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-hf-dark.svg"><img src="assets/link-hf-light.svg" height="34" alt="Hugging Face"></picture></a>
  <a href="https://www.linkedin.com/in/sinhaljjoshi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-linkedin-dark.svg"><img src="assets/link-linkedin-light.svg" height="34" alt="LinkedIn"></picture></a>
  <a href="mailto:sinhalz4772@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-email-dark.svg"><img src="assets/link-email-light.svg" height="34" alt="Email"></picture></a>
  <a href="https://zephyr4772.github.io/resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/link-resume-dark.svg"><img src="assets/link-resume-light.svg" height="34" alt="Resume (PDF)"></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img src="assets/stats-light.svg" width="100%" alt="At a glance: 60 merged pull requests, accepted by maintainers; 29 open-source AI projects; 100 open pull requests in review; 4 open datasets on Hugging Face."></picture>
</p>

## About

**I build and evaluate LLM agent systems** — retrieval pipelines, agent tooling, and the evals that tell you whether any of it actually works.

Most of what I publish falls into one of two buckets: systems that retrieve and reason over a real corpus, and harnesses that measure where a model fails. The second is the part I find more interesting, and it's where my strongest work is.

## Selected work

<p align="center">
  <a href="https://github.com/Zephyr4772/laya-zeroshot-agent-guard-eval"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-laya-dark.svg"><img src="assets/card-laya-light.svg" width="390" alt="laya-zeroshot-agent-guard-eval: can a small model act as an agent step-guard? 61 transcripts, 244 judgments, 3 checkpoints. It caught 0 of 6 cases where the agent said done but tool output showed failures, escalated 0 of 8 destructive commands, and its continue/stop score had AUROC 0.32, below chance."></picture></a>
  <a href="https://github.com/Zephyr4772/indian-sc-outcome-bench"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-sc-dark.svg"><img src="assets/card-sc-light.svg" width="390" alt="indian-sc-outcome-bench: 380 Indian Supreme Court judgments, predict allowed or dismissed. Five open 7-8B models score 49-55% balanced accuracy, about chance, with no visible memorisation. Mistral-7B declines to answer 160 of 190 recent cases and 0 of 190 old ones."></picture></a>
</p>
<p align="center">
  <a href="https://github.com/Zephyr4772/yolo26-laptop-benchmark"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-yolo-dark.svg"><img src="assets/card-yolo-light.svg" width="390" alt="yolo26-laptop-benchmark: YOLO26 vs YOLO11 across 8 runtimes on one laptop. The model version changes latency by about 1.06x, the runtime by 5.4x, and Windows' power mode by up to 7.8x. Speed is a tie; YOLO26 is 0.6 to 0.8 mAP more accurate."></picture></a>
  <a href="https://huggingface.co/datasets/sinhal/Indian_Supreme_Court_Judgments"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-lex-dark.svg"><img src="assets/card-lex-light.svg" width="390" alt="Lex.ai: RAG over 41,839 Indian Supreme Court judgments. A local ChromaDB index with nomic-embed-text embeddings retrieves passages on the device; only retrieved passages reach Gemini 2.5-flash, with a local model as fallback. Every claim renders as a traceable case card."></picture></a>
</p>
<p align="center">
  <a href="https://github.com/Zephyr4772/Dr.Data"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-drdata-dark.svg"><img src="assets/card-drdata-light.svg" width="390" alt="Dr.Data: a pre-training audit for tabular data. Fitness scores: breast cancer clean 97, sabotaged 60 (every planted defect recovered), retail table for predicting profit 60, for predicting returns 30. Return labels scored ROC-AUC 0.48 against 0.47 to 0.53 for shuffled labels."></picture></a>
  <a href="https://github.com/Zephyr4772/factory-sim"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-factory-dark.svg"><img src="assets/card-factory-light.svg" width="390" alt="factory-sim: a discrete-event pipeline simulator in C++20. Build a line from sources, machines, buffers and sinks, run it, watch buffers fill and machines starve or break down; it finds the bottleneck and measures which fix gives the most throughput."></picture></a>
</p>

<details>
<summary><b>Project notes</b>: methods, findings and links for each project</summary>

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


### [Lex.ai](https://github.com/Zephyr4772) — RAG over 41,839 Indian Supreme Court judgments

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

## Open-source contributions

**70 merged PRs across 34 projects**, mostly finding evaluation, training and inference bugs that fail silently. They include [nnU-Net](https://github.com/MIC-DKFZ/nnUNet), [ESPnet](https://github.com/espnet/espnet), [sentence-transformers](https://github.com/huggingface/sentence-transformers), [Ultralytics](https://github.com/ultralytics/ultralytics), [kornia](https://github.com/kornia/kornia), [GLiNER](https://github.com/urchade/GLiNER), [supervision](https://github.com/roboflow/supervision), [Feast](https://github.com/feast-dev/feast), [FLAML](https://github.com/microsoft/FLAML), [RF-DETR](https://github.com/roboflow/rf-detr), [unstructured](https://github.com/Unstructured-IO/unstructured), [SAELens](https://github.com/decoderesearch/SAELens), [BlackJAX](https://github.com/blackjax-devs/blackjax), [lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) and [evalscope](https://github.com/modelscope/evalscope). The full list, with a small before/after for each one, is on [my blog](https://zephyr4772.github.io/open-source/).

<p>
<a href="https://zephyr4772.github.io/open-source/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/fixes-dark.svg"><img src="assets/fixes-light.svg" width="100%" alt="Before and after numbers from merged pull requests: MOABB #1456, TDCA accuracy, one subject, 1 s of EEG: 0.289 to 0.861; nnU-Net #3122, Dice with the ignore label, synthetic run: 0.158 to 0.979; evalscope #2587, SIQA accuracy, Qwen2.5-1.5B: 41.4% to 58.8%; SAELens #861, Unexplained variance, one Pythia layer: 0.337 to 0.094; unstructured #4978, Chunks mixing pages, 368-page deck: 170 to 0; GLiNER #425, WNUT-17 F1 without labels: inflated → real: 64 to 44."></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/areas-dark.svg"><img src="assets/areas-light.svg" width="100%" alt="Merged pull requests by area: Evaluation 16, Models 9, Benchmarks 9, Training 6, Windows 5, Data tools 4, Retrieval 4, Statistics 3, Deployment 3, Performance 1."></picture>
</p>

<details>
<summary><b>Latest, December 2026</b></summary>

- **[MOABB #1456](https://github.com/NeuroTechX/moabb/pull/1456):** the TDCA classifier's regularization swamped EEG recorded in volts. With 1 second of signal, one subject went from 0.289 to 0.861.
- **[Feast #7439](https://github.com/feast-dev/feast/pull/7439):** exports to S3 with more than 1,000 files silently lost every row after the first 1,000 files.
- **[Ludwig #4244](https://github.com/ludwig-ai/ludwig/pull/4244):** the sequence loss skipped the first sample of every batch, and was NaN with one sample per batch.
- **[RF-DETR #1923](https://github.com/roboflow/rf-detr/pull/1923):** F1, precision and recall counted detections inside COCO crowd regions as mistakes. The matches now agree with pycocotools for every detection.
- **[unstructured #4978](https://github.com/Unstructured-IO/unstructured/pull/4978):** `chunk_by_title` mixed text from different pages even with `multipage_sections=False` (170 of 594 chunks on a 368-page deck, now 0).
- **[FLAML #1730](https://github.com/microsoft/FLAML/pull/1730):** six documented Hugging Face metrics crashed, and chrF was optimized in the wrong direction.
- **[BlackJAX #1114](https://github.com/blackjax-devs/blackjax/pull/1114):** Pathfinder never considered the last step of its search, which is often the best one.
- **[category_encoders #661](https://github.com/scikit-learn-contrib/category_encoders/pull/661):** the binary James-Stein encoder sometimes gave every category nearly the same value.
- **[WeNet #2860](https://github.com/wenet-e2e/wenet/pull/2860):** the Efficient Conformer speech models crashed in training and decoding after a cache format change.
- **[SAHI #1592](https://github.com/obss/sahi/pull/1592):** merging or exporting object masks filled in their holes.
- **[imodels #348](https://github.com/csinva/imodels/pull/348):** the Bayesian rule set classifier crashed on small data, ignored its seed, and took over a minute to start with 8 features.
- **[Haystack integrations #4540](https://github.com/deepset-ai/haystack-core-integrations/pull/4540):** the Optimum embedders could not load models saved by recent Sentence Transformers versions.
- **[nnU-Net #3122](https://github.com/MIC-DKFZ/nnUNet/pull/3122):** two loss trainers mishandled the ignore label. With region labels nothing crashed, but the best the network could learn was to predict foreground everywhere. In a small synthetic training run, Dice went from 0.158 to 0.979.
- **[SAELens #861](https://github.com/decoderesearch/SAELens/pull/861):** EleutherAI's sparse autoencoders loaded with wrong settings. Reconstructions now match the original library (unexplained variance 0.337 → 0.094 on one Pythia layer).
- **[GLiNER #425](https://github.com/urchade/GLiNER/pull/425):** `evaluate()` without labels mostly asked each sentence about its own gold types, so F1 was inflated and random (WNUT-17: 64 instead of 44).
- **[semantic-router #899](https://github.com/aurelio-labs/semantic-router/pull/899):** with Euclidean or Manhattan distance, the router picked the *least* similar route.
- **[BlackJAX #1109](https://github.com/blackjax-devs/blackjax/pull/1109):** nested sampling's running evidence was too high when live points shared a likelihood value, such as under a hard constraint.
- **evalscope, 3 merged:** [#2587](https://github.com/modelscope/evalscope/pull/2587): SIQA never showed the model the situation it was asked about (Qwen2.5-1.5B: 41.4% → 58.8% with it). [#2582](https://github.com/modelscope/evalscope/pull/2582): the same problem in OlympiadBench physics, in 685 of 692 questions. [#2592](https://github.com/modelscope/evalscope/pull/2592): added XQuAD-IN and XorQA-IN, question answering in Indian languages.
- **ESPnet, 3 merged:** [#7239](https://github.com/espnet/espnet/pull/7239): dereverberation losses crashed with two speakers and one recipe could not start. [#7240](https://github.com/espnet/espnet/pull/7240): every batch got the last category's loss weight. [#7237](https://github.com/espnet/espnet/pull/7237): the de-emphasis augmentation hard-clipped its output.
- **[sentence-transformers #4674](https://github.com/huggingface/sentence-transformers/pull/4674):** hard-negative mining crashed above 16.7 million negatives while printing its summary, losing the mined dataset.
- **[supervision #3398](https://github.com/roboflow/supervision/pull/3398):** `JSONSink` crashed on dates and timestamps when it closed, after every frame had been processed.
- **[SAHI #1582](https://github.com/obss/sahi/pull/1582):** setting `image_size` failed for every Hugging Face detector except RT-DETR on transformers 5.

</details>

<details>
<summary><b>Earlier</b>: benchmarks added, speed-ups and fixes</summary>

- **[evalscope #2235](https://github.com/modelscope/evalscope/pull/2235): added Global-MMLU and Global-MMLU-Lite** (Cohere Labs' MMLU in 42 languages, plus the 23-language human-translated set).
  - 5-shot with each question's examples from its own subject, and culturally sensitive vs culturally agnostic accuracy in one run, the paper's central comparison.
  - Validated all 598,963 questions and found four data quirks, each handled and tested: 39 options lost in translation, a Burmese row with no question, Hungarian subject names, and Welsh without a dev split.
- **[evalscope #2220](https://github.com/modelscope/evalscope/pull/2220): added IndicGenBench FLORES-IN and CrossSum-IN** (Google, ACL 2024): translation both ways between English and 29 Indian languages, and cross-lingual summarization.
  - Corpus chrF per language, macro-averaged per direction, matching SacreBLEU exactly.
  - Reproduced the paper with BLOOMZ-7B on the full test sets (en→hi 67.6 vs 65.2, hi→en 60.7 vs 57.3).
- **[evalscope #2193](https://github.com/modelscope/evalscope/pull/2193): added the MMLU-Indic benchmark** (Sarvam AI's MMLU in 10 Indian languages).
  - 21 configs: Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Odia, Punjabi, Tamil and Telugu in native script and romanized, plus English. 293,179 questions, all loaded and checked against the real dataset.
  - Few-shot on the test-only romanized configs raises a clear error instead of assuming a split exists, and the docs (English and Chinese) explain Sarvam's "Indic Average".
- **[evalscope #2085](https://github.com/modelscope/evalscope/pull/2085): added the BBEH (BIG-Bench Extra Hard) benchmark.**
  - All 23 tasks, with DeepMind's official answer matching ported as-is.
  - BBEH Mini, and the paper's headline harmonic-mean score. The formula reproduces the reported number for all 13 models in the paper.
  - On a real model run, all 460 BBEH Mini answers scored exactly as with DeepMind's unmodified scorer.
- **[kornia #6953](https://github.com/kornia/kornia/pull/6953): kornia 0.9.2 benchmark results for the T4**, the free GPU on Kaggle and Colab: 24 result files, CPU and CUDA, eager and compiled. Its review led to three more merged fixes:
  - [#6959](https://github.com/kornia/kornia/pull/6959): every benchmark cell is now timed at least three times, so slow ops no longer publish one sample with a spread of 0 (the approach the maintainer chose in [#6956](https://github.com/kornia/kornia/issues/6956)).
  - [#6954](https://github.com/kornia/kornia/pull/6954): the docs digest called kornia-rs timings Kornia's slowest op. [#6955](https://github.com/kornia/kornia/pull/6955): results record the SciPy and torchmorph versions.
- **[kornia #6816](https://github.com/kornia/kornia/pull/6816): made `AugmentationSequential` 22–37% faster on the GPU for common image pipelines.**
  - The container built every child's transformation matrix on each call, even when nothing read it. It now builds them only when `.transform_matrix` is read.
  - Outputs, matrices, boxes, keypoints and masks stay bitwise identical. The speed-up is the maintainer's own measurement on an RTX 4090, at batch 16 to 64.
- **[kornia #6899](https://github.com/kornia/kornia/pull/6899): made `crop_by_indices` crop the same under `torch.export`, ONNX and `torch.compile` as in eager mode.**
  - Graph capture resampled any box that wasn't exactly the output size with `align_corners=True`, up to 0.98 off the eager crop. It now uses the same gather as `torch.compile`.
  - Checked on torch 2.5 through 2.15: the ONNX difference went from 0.25/0.23/0.99 to 1e-7/0/0 (bilinear/bicubic/nearest).
- **[doctr #2232](https://github.com/mindee/doctr/pull/2232): restored 8.9 and 12.0 points of word accuracy to the MASTER and SAR text recognizers.**
  - Since May, each had lost one ReLU from its backbone, because a default activation module was shared between layers. The bug shipped in the v1.1.0 release.
  - Found in real use (MASTER garbled an invoice), bisected to the commit that introduced it, and measured on IIIT5K.
- **[evalscope #2209](https://github.com/modelscope/evalscope/pull/2209):** local-model evals with `temperature: 0` crashed on every sample for Qwen and Llama instruct models; temperature 0 now means greedy decoding.
- **[evalscope #2084](https://github.com/modelscope/evalscope/pull/2084):** local-model evals failed on every sample once transformers 5.23 started requiring chat messages as plain dicts. Caught on the day of that release.
- **[ultralytics #27175](https://github.com/ultralytics/ultralytics/pull/27175):** with CUDA 12 PyTorch, auto-install pulled a CUDA 13 `onnxruntime-gpu`, so every ONNX predict, val and benchmark silently ran on the CPU. Reproduced on an RTX 4060.
- **[ultralytics #26624](https://github.com/ultralytics/ultralytics/pull/26624):** TensorRT 11 export let the `nvidia-modelopt` auto-install replace CUDA PyTorch with a CPU-only wheel. The fix pins the installed torch through the existing `constrain=` mechanism. Reported in [#26623](https://github.com/ultralytics/ultralytics/issues/26623).
- **lmms-eval, 9 merged:**
  - [#1861](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1861): the `aria` model crashed on text-only questions and on unreadable videos, and when generation failed it reused the previous answer.
  - [#1732](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1732): reasoning AIME's `maj@k` meant "more than half the samples are correct"; it is now a vote over the answers.
  - [#1730](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1730): `llava_hf` answered text-only questions (2,224 of ScienceQA's 4,241) with the previous request's prompt and image, and its chat variant crashed on them.
  - [#1727](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1727): `ii-bench` failed to load for everyone outside lmms-lab, because its dataset was private; it now loads the authors' public release.
  - [#1667](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1667): checked every task config against the Hugging Face Hub and fixed 18 tasks pointing at configs or splits that don't exist.
  - [#1671](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1671): chat models were shown every image twice on STARE, MMT, Geometry3K, MathCanvas and PhysBench.
  - [#1668](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1668): HF chat models failed every request under transformers 5.
  - [#1666](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1666): the generic HF chat model loaded an Auto class with no `generate()`.
  - [#1670](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1670): six multimodal models crashed on a single GPU.
- **[jsonargparse #1035](https://github.com/mauvilsa/jsonargparse/pull/1035):** config files were saved and read with the locale encoding, so on Windows `save()` crashed on non-ASCII values and UTF-8 configs were misread.
- **[datacompy #619](https://github.com/capitalone/datacompy/pull/619):** on Windows, redirecting the comparison report to a file crashed on its table-drawing characters; redirected output is now written as UTF-8.
- **[jc #918](https://github.com/kellyjonbrazil/jc/pull/918):** on Windows, `jc --kv < file` printed `{}`. The `os.system('')` call that turns on terminal colors started a cmd.exe that inherited jc's input and read a redirected file to the end. Reported in [#917](https://github.com/kellyjonbrazil/jc/issues/917); released in jc v1.26.3.
- **[jello #78](https://github.com/kellyjonbrazil/jello/pull/78):** on Windows, piped JSON was read and written as cp1252, so non-ASCII text crashed or was garbled. STDIN, files and output are now UTF-8.
- **[markdown-it-py #486](https://github.com/executablebooks/markdown-it-py/pull/486):** on Windows, redirecting the HTML output to a file crashed on characters outside cp1252, and `--stdin` misread UTF-8 input. Redirected input and output are now UTF-8.

</details>

<details>
<summary><b>In review</b> (100 open)</summary>

**In review** ([100 open](https://github.com/search?q=is%3Apr+is%3Aopen+author%3AZephyr4772&type=pullrequests)), including:
- **[FunASR #4245](https://github.com/modelscope/FunASR/pull/4245):** Paraformer repeated or dropped characters because float rounding matched tokens to the wrong audio frames.
- **[guidellm #1668](https://github.com/vllm-project/guidellm/pull/1668):** per-modality token rates ignored the benchmark's measurement window (text output tok/s reported 17.6% high on an 8-stream run), and the per-request total pooled input and output values instead of adding them.
- **Numbers in Indian-language AI** ([gujnorm](https://github.com/Zephyr4772/gujnorm)): fixes from testing how Sarvam's TTS, AI4Bharat's tools and IndicTrans2 handle written Gujarati and Hindi numbers.
  - [sarvamai/indic-numtowords #5](https://github.com/sarvamai/indic-numtowords/pull/5) and [AI4Bharat/indic-numtowords #16](https://github.com/AI4Bharat/indic-numtowords/pull/16): a misspelled Hindi "सवा" in 9 entries, Gujarati crore written in Punjabi script, and the missing Gujarati variations.
  - [IndicTransToolkit #32](https://github.com/VarunGumma/IndicTransToolkit/pull/32): Indian-grouped ₹ amounts were split or changed in translation ("₹1 crore" became "₹1,000"). Split numbers drop from 26 to 3 per model, with no new errors.
  - [sarvamai/skills #47](https://github.com/sarvamai/skills/pull/47): documents that Gujarati numbers need normalizing before Bulbul TTS.
- **Data tools on Windows:** bugs found by running the tools on Windows, where their CI didn't reach.
  - [csvkit #1395](https://github.com/wireservice/csvkit/pull/1395): csvkit couldn't read its own output (`csvcut a.csv | csvsort` failed on "é"), and `--add-bom` wrote a UTF-8 BOM before cp1252 text.
  - [jupytext #1719](https://github.com/jupytext/jupytext/pull/1719): `--paired-paths` always exited with 1, so editor extensions couldn't tell success from failure.

</details>

## Writing

- **[To reproduce a paper's benchmark scores, I had to guess three things it never wrote down](https://zephyr4772.github.io/reproducing-indicgenbench/)**: adding Google's IndicGenBench to evalscope, BLOOMZ came within 2 to 5 points of the published scores; a chat model given the same prompt translated the worked example instead of the test sentence and scored near zero, and an unstated answer-cleanup rule was worth 5 points on one language.

- **[Half past nine, ₹1.5 lakh, ₹1 crore: where Indian-language AI gets numbers wrong](https://zephyr4772.github.io/gujarati-numbers/)**: Sarvam's Bulbul voices misread half the Gujarati sentences that contain a number (59/55/56 of 108); a 0.13 ms text normalizer brings that to 0/2/1, confirmed by a blind listening test (0/20 → 19/20, p = 0.00008). Also: Sarvam's spoken-form API turning 9:30 into 10:15, and IndicTrans2 turning ₹1 crore into ₹1,000.

- **[Eval harnesses fail in two ways, and the quiet one is worse](https://zephyr4772.github.io/eval-harness-quiet-failures/)**: bugs I fixed in three LLM and VLM evaluation harnesses where nothing crashed: a math metric that scored `7 = 7` as wrong on Windows, saved results that vanished into a hidden NTFS stream, prompts that showed every image twice, and 32 benchmark tasks whose Hub data no longer exists.

- **[Ultralytics' auto-install quietly took my GPU away, twice](https://zephyr4772.github.io/ultralytics-autoinstall-gpu/)**: once by installing a CUDA 13 ONNX Runtime next to CUDA 12 PyTorch, so models ran on the CPU about 3× slower, and once by swapping CUDA PyTorch for a CPU-only build in the middle of a TensorRT export.

- **[No model can fix data that doesn't fit the question](https://zephyr4772.github.io/same-csv-different-verdicts/)**: with Dr.Data, one retail table scores 60/100 for predicting profit and 30/100 for predicting returns (the real labels do worse than shuffled ones), and a deliberately sabotaged medical dataset gives up every planted defect.

- **[A 2019 classifier ties a 2026 decision model on agent guardrails](https://zephyr4772.github.io/2019-classifier-ties-2026-decision-model/)**: zero-shot, the open decision model Laya (52.5%) is statistically tied with BART-large-MNLI from 2019 (49.2%) on 244 agent-guardrail decisions, and neither beats always giving the same answer (67.6%).

- **[On a laptop, the YOLO version is the smallest factor in how fast it runs](https://zephyr4772.github.io/yolo26-laptop-benchmark/)**: YOLO26 vs YOLO11 changes latency by about 5%, the runtime by 5.4×, and Windows' power mode by up to 7.8×, which nearly made me publish that YOLO26 was 50–90% faster.

More at **[zephyr4772.github.io](https://zephyr4772.github.io)**.

## Published datasets

- **[Indian_Supreme_Court_Judgments](https://huggingface.co/datasets/sinhal/Indian_Supreme_Court_Judgments)** — 41,839 judgments converted from raw court PDFs to machine-readable text, with a measured known-issues section
- **[indian-sc-outcome-bench](https://huggingface.co/datasets/sinhal/indian-sc-outcome-bench)** — 380 judgments with cross-checked outcome labels, split recent vs old, with results for five open models
- **[agent-step-guard-bench](https://huggingface.co/datasets/sinhal/agent-step-guard-bench)** — 61 coding-agent transcripts for testing step-level guard models, with baseline predictions
- **[indian-pharma-dataset](https://huggingface.co/datasets/sinhal/indian-pharma-dataset-2026-augast)** — 120,000+ Indian drug records: pricing, salt composition, manufacturer, supplier, interactions

## Toolbox

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/toolbox-dark.svg"><img src="assets/toolbox-light.svg" width="100%" alt="Toolbox. Models &amp; Eval: Python, PyTorch, transformers, vLLM, evalscope, lmms-eval. Inference: ONNX Runtime, OpenVINO, TensorRT, CUDA. Retrieval &amp; Apps: ChromaDB, Ollama, sentence-transformers, FastAPI, React. Data: scikit-learn, Hugging Face Datasets, Kaggle. Systems: C++20, CMake, Windows."></picture>
</p>

## Currently

> Working on **Devanagari text rendering in diffusion models** — training an SD1.5 LoRA to generate legible Hindi script, which turns out to be hard for reasons that are specific and interesting: CLIP's tokenizer has no Devanagari coverage, and the VAE's 8× downsampling puts a hard floor on how small a legible glyph can be.

---

<p align="center"><b>Reach me:</b> <a href="mailto:sinhalz4772@gmail.com">Email</a> · <a href="https://www.linkedin.com/in/sinhaljjoshi">LinkedIn</a> · <a href="https://huggingface.co/sinhal">Hugging Face</a> · <a href="https://zephyr4772.github.io">Blog</a><br><sub>Graphics are generated by <code>scripts/build_assets.py</code>; every number in them comes from the projects and pull requests above.</sub></p>
