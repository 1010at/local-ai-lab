# Android benchmark protocol template / Android 低发热评测模板

A reproducible benchmark needs the same model, a fixed input, recorded conditions, and honest limits. Fill every field; write “not measured” when needed.

## 1. Device and environment
- Device model / codename:
- SoC / cores / RAM:
- OS and build number:
- App / runtime and version:
- Model file name, quantisation, SHA-256:
- Storage free space:
- Battery level / charging state:
- Ambient temperature (if measured):
- Screen state / brightness, airplane mode, background apps:
- CPU/NPU/GPU offload settings and thread count:
- Thermal/power limit or throttling state:

## 2. Input
- Audio: fixed WAV/MP3 path, duration, sample rate, SHA-256 (use CC0/self-recorded/clearly licensed audio):
- Text: exact text and language:
- Number of runs: at least 3 cold starts and 5 warm runs, unless impossible.

## 3. Measurements
| Run | Cold/Warm | Wall-clock ms | Time to first output | Peak memory (PSS/RSS) | CPU/GPU/NPU (%) | Battery temp start/end | Notes |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |

- Report latency as model load + preprocessing + inference + postprocessing; say what is included.
- For ASR, report text output or link to a human-checked transcript; do not treat ASR output as ground truth.
- For TTS/VITS, report audio duration, sample rate, and generation time; state whether output was listened to by a human.

## 4. Thermal observation (if available)
- Measurement method (e.g. adb dumpsys battery temperature, thermal zone):
- For a sustained test: loop the same input for 10–15 minutes and record temperature/latency at fixed intervals.
- Note that battery temperature is not die temperature, may lag, and varies by device. Do not claim a chip temperature unless directly measured.

## 5. Summary
- Median/max latency:
- Median/max peak memory:
- Temperature change:
- Compared with baseline:
- Pass/fail criteria used:
- Known issues and caveats: