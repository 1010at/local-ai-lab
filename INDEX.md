# Community Index / 社区共建索引

> 本表由 GitHub Actions **自动维护**。贡献者无需 PR、Issue 或写权限：在自己的仓库发布 Release，添加 `.local-ai-lab.json` 清单并把仓库 topic 设为 `local-ai-lab`。说明见 [AUTOMATION.md](AUTOMATION.md)。
> This table is maintained automatically by GitHub Actions. Publish a Release in your own repo, add `.local-ai-lab.json`, and set the repo topic to `local-ai-lab`. No PR, Issue, or write access required. See [AUTOMATION.md](AUTOMATION.md).

<!-- AUTO-INDEX:START -->
| Name | Type | Devices / Language | GitHub Release | Hugging Face (optional) | License / upstream source | Device-tested? | Known issues |
|---|---|---|---|---|---|---|---|
<!-- AUTO-INDEX:END -->

<!-- Example manifest (not used by automation): see .local-ai-lab.example.json -->

## What can be listed
- Android / desktop demos and tools for ASR, TTS/VITS, LLM, VLM, image/video generation, OCR
- Model conversions and quantization (ONNX / MNN / llama.cpp / GGUF / QNN / HiAI)
- Benchmarks, especially on-device latency / RAM / thermal / power reports
- Device, SoC, GPU and NPU research: Kirin, Snapdragon, MediaTek, Apple, NVIDIA, AMD, Intel, Moore Threads, 信创/domestic compute (Ascend, Hygon, Cambricon, MetaX, etc.)
- Legally redistributable datasets and manually checked transcripts
- Documentation, evaluations, and reproductions

## Acceptance gate
- A working Release is provided; no placeholder URLs; Hugging Face link (if any) must be https://huggingface.co/...
- License and upstream source are stated. Do not submit unlicensed character weights, voice clones, raw anime/game recordings, or subtitles.
- A device-tested claim includes device, OS/build, date, and test conditions. If not tested, say so.
- No credentials, tokens, serial numbers, private logs, or personal information.
- The automation validates structure and links, not the truth of claims. Maintainers may exclude invalid or abusive entries.