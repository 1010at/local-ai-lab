# Device & capability research notes

Public-safe summaries of experiments on our Android devices and x86 test hosts. For wider PC, domestic/信创, MediaTek and Apple platform maps (not measured here), see [HARDWARE.md](HARDWARE.md). **Status labels:** Verified (tested and recorded) · Prototype (works only in a research harness) · Not verified / Not yet tested.  
本文件是公开可读的研究摘要；**验证 / 原型 / 未验证** 严格区分，未测能力不写成已支持。

## 设备 / Devices

| Device | SoC / accelerator | OS / RAM | Role in our research |
|---|---|---|---|
| Xiaomi Mi 5C | Pinecone Surge S1, ARM CPU | Android 7.1, ~2.8 GB | Low-end baseline; local LLM and voice tests |
| Huawei MatePad (BAH3-W59) | Kirin 820; HiAI NPU libs present | Android 10, ~5.9 GB | Kirin NPU research; LLM/voice prototypes |
| Xiaomi MIX Flip (2405CPX3DC) | Snapdragon 8 Gen 3 (SM8650), Adreno 750, QNN HTP | Android 17, ~11.4 GB | Strongest mobile test target; LLM benchmark, QNN HTP microbenchmarks |
| `b` (Windows host) | Intel i5-10210U, CPU only | 15.8 GB, no NVIDIA GPU | CPU-only model runs and conversions |
| C340 (Linux host) | Pentium 4417U, CPU only | 4 GB | CPU-only experiments |

Kirin 990 appears in an earlier cross-device microbenchmark only; it is not currently listed as an available test unit. Kirin 970/990 platform notes exist, but no end-to-end result is claimed here.

## 1. Local LLM
- **Verified app benchmark (MIX Flip):** `qwen2.5-0.5b-q4.gguf` — **31.51 tok/s**, time-to-first-token **154.5 ms**, total **895 ms**. Mi 5C baseline: **6.24 tok/s**.
- **Not verified:** model download flow, GPU/NPU backend switching, sustained thermal behavior, and other LLMs. The benchmark is not a claim that GPU/NPU inference is active.
- Earlier internal prototype: Qwen3.5-0.8B 24-layer C++ engine reported about 7 s prefill / ~0.29 s per token on the tablet. Treat this as an early prototype measurement, not a general product benchmark.

## 2. Accelerators: Kirin / Snapdragon

### Kirin 820 / HiAI
- Research notes record HiAI client/executor/OM libraries present under `/vendor/lib64` on the MatePad, but the earlier app capability check looked for different filenames and did not recognize this backend.
- Huawei HiAI DDK access requires a Huawei developer account and real-name agreement; converting models to `.om` is done with desktop tools, not directly on the phone.
- NNAPI support is reported to be partial on Kirin devices; we did not rely on it for a performance claim.
- **Status: research only; no end-to-end NPU acceleration integrated into the app.**

### Snapdragon 8 Gen 3 / QNN HTP
- **Single-projection microbenchmark (MIX Flip, 16×3584 input, one down-projection):** QNN HTP FP16 median **2.1228 ms**; ARM NEON 4-thread **14.4945 ms** (FP32), Vulkan **9.6772 ms**, OpenCL **10.4561 ms**. Precision differs between rows.
- HTP context setup took **947.361 ms**, graph finalize **92.968 ms**, first execution **11.684 ms**. These are not included in the 2.1228 ms figure. Output check on the test: max absolute error **8.099e-5**, cosine **0.99999996** against FP32 reference. This validates only this projection test, not full-model quality.
- **Status: microbenchmark in a standalone harness; not integrated into the app and not an end-to-end speedup claim.**

### Hybrid NPU + CPU prototype (three devices)
Only QKV and O projections were sent to the accelerator (HiAI HIGH Gemm or QNN HTP V75 FP16); other operations stayed on CPU. Totals below are research-harness latency in milliseconds, not app timings.

| Device | 16-token CPU / accelerated | 1-token CPU / accelerated | 256 MiB prefill / decode target |
|---|---|---|---|
| Kirin 990 (earlier comparison) | 92.66 / 50.49 ms | 10.70 / 8.83 ms | HiAI / HiAI |
| Kirin 820 (MatePad) | 27.87 / 20.68 ms | 7.65 / 8.50 ms | HiAI / CPU |
| Snapdragon 8 Gen 3 (MIX Flip) | 64.82 / 41.92 ms | 13.56 / 10.74 ms | HTP / HTP |

- Caveats: fixed run order, temperature and clocks were not locked; HiAI internal fallback was not ruled out; not all accelerators or batch sizes are covered. Automatic fallback on accelerator failure was not implemented.
- **Status: research prototype; not wired into the Android app UI; not a production benchmark.**

## 3. Image generation
- **No verified generated image yet.**
- Attempt with the official MNN Chat 0.8.3 Android app: the text-to-image model downloaded, but entering the model page crashed with `UnsatisfiedLinkError: DiffusionSession.initNative` (an upstream issue was reported; the app was uninstalled and its downloaded model removed).
- LocalDream on MIX Flip: a 4.2 GB NPU image model loaded, but the generation test was interrupted before producing an image; **no timing, peak-memory, or output claim is made**.
- Image generation remains a research direction, not a supported feature.

## 4. OCR, video, and vision
- **OCR:** not yet tested; no local OCR performance or accuracy result is claimed. Open for contributors.
- **Video generation:** not yet tested; no local video generation result is claimed. Open for contributors.
- **Vision / VLM:** a 12-layer Qwen3.5 vision prototype still had numerical errors outside tolerance and was not finalized. Do not treat it as a working feature.
- **Wake word:** sherpa-onnx KWS Zipformer 3.3M int8 was validated on-device in earlier work.

## 5. Voice (ASR / TTS / VITS)
See [VOICE.md](VOICE.md) for the detailed four-language status. Summary: several ASR engines and TTS/VITS models ran on x86 CPU; ordinary sentences mostly work, names/proper nouns are often wrong, songs remain unreliable, and low-heat on-device execution is not yet validated.

## How to reproduce or extend
- Publish code, commands, model revision/hash, OS build, device, and raw results in **your own repository Release**.
- Add one row to [INDEX.md](INDEX.md) via Pull Request. Link to a license and upstream source; mark untested items as "not tested".
- Do not include tokens, credentials, serial numbers, private endpoints, or raw anime/game recordings/subtitles in reports.

These notes are sanitized summaries of our own experiments and public upstream documentation; they may become outdated. Re-run on your device before relying on a number.