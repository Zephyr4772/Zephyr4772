# Open-source contributions in detail

Notes on selected pull requests. Every merged one, with a small before/after, is on [my blog](https://zephyr4772.github.io/open-source/).

## December 2026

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

## Earlier: benchmarks added, speed-ups and fixes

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
- **lmms-eval, the first nine:**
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

## In review

A selection. [All open pull requests](https://github.com/search?q=is%3Apr+is%3Aopen+author%3AZephyr4772&type=pullrequests).

- **[FunASR #4245](https://github.com/modelscope/FunASR/pull/4245):** Paraformer repeated or dropped characters because float rounding matched tokens to the wrong audio frames.
- **[guidellm #1668](https://github.com/vllm-project/guidellm/pull/1668):** per-modality token rates ignored the benchmark's measurement window (text output tok/s reported 17.6% high on an 8-stream run), and the per-request total pooled input and output values instead of adding them.
- **Numbers in Indian-language AI** ([gujnorm](https://github.com/Zephyr4772/gujnorm)): fixes from testing how Sarvam's TTS, AI4Bharat's tools and IndicTrans2 handle written Gujarati and Hindi numbers.
  - [sarvamai/indic-numtowords #5](https://github.com/sarvamai/indic-numtowords/pull/5) and [AI4Bharat/indic-numtowords #16](https://github.com/AI4Bharat/indic-numtowords/pull/16): a misspelled Hindi "सवा" in 9 entries, Gujarati crore written in Punjabi script, and the missing Gujarati variations.
  - [IndicTransToolkit #32](https://github.com/VarunGumma/IndicTransToolkit/pull/32): Indian-grouped ₹ amounts were split or changed in translation ("₹1 crore" became "₹1,000"). Split numbers drop from 26 to 3 per model, with no new errors.
  - [sarvamai/skills #47](https://github.com/sarvamai/skills/pull/47): documents that Gujarati numbers need normalizing before Bulbul TTS.
- **Data tools on Windows:** bugs found by running the tools on Windows, where their CI didn't reach.
  - [csvkit #1395](https://github.com/wireservice/csvkit/pull/1395): csvkit couldn't read its own output (`csvcut a.csv | csvsort` failed on "é"), and `--add-bom` wrote a UTF-8 BOM before cp1252 text.
  - [jupytext #1719](https://github.com/jupytext/jupytext/pull/1719): `--paired-paths` always exited with 1, so editor extensions couldn't tell success from failure.
