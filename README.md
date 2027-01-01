# local-ai-lab

**Offline, low-heat mobile AI tooling, device research & open benchmarks**
**手机 / 平板离线低发热 AI 工具、设备研究与公开基准**

[中文](#中文) | [English](#english) | [日本語](#日本語) | [한국어](#한국어)

> Community index only. We do not host raw anime/game audio, subtitles, or unlicensed model weights.  
> 仅做公开导航，不托管原始番剧/游戏音频、字幕或未授权模型权重。

**Quick links:** [Community INDEX](INDEX.md) · [Research notes](RESEARCH.md) · [Hardware & compute map](HARDWARE.md) · [Voice track (ASR/TTS/VITS)](VOICE.md) · [Automated index](AUTOMATION.md) · [Contributing](CONTRIBUTING.md) · [License](LICENSE)

**Gitee mirror / 国内镜像:** [Repo](https://gitee.com/aqoursliellas/local-ai-lab) · [Releases / 发行版下载](https://gitee.com/aqoursliellas/local-ai-lab/releases)

## 中文

### 这是什么
`local-ai-lab` 是一个公开共建项目，关注如何让手机和平板**离线、低发热**地运行 AI：
ASR（语音识别）、TTS/VITS（语音合成）、LLM / VLM（大模型与多模态）、图像生成、视频生成、OCR，以及麒麟、骁龙等移动芯片的 NPU/GPU 加速研究。

### 已有研究与当前状态
- **语音（ASR/TTS/VITS）**：已实测多套语音模型，普通句子可识别/合成，但人名、专名和带伴奏歌曲仍不可靠；手机端低发热尚未验证。详见 [VOICE.md](VOICE.md)。
- **本地大模型**：小米 MIX Flip 上 `qwen2.5-0.5b-q4.gguf` 的 App 跑分为 31.51 tok/s、首字 154.5ms、总耗时 895ms；5c 为 6.24 tok/s。GPU/NPU 后端切换尚未验证。
- **NPU 研究**：已做麒麟 820（HiAI）与骁龙 8 Gen 3（QNN HTP）的调研和逐层/混合推理微基准，**还不是 App 中可用的端到端功能**。详见 [RESEARCH.md](RESEARCH.md)。
- **图像生成**：目前没有成功产出图片；MNN Diffusion 0.8.3 在 Android 上加载崩溃，LocalDream 测试未完成。
- **OCR、视频生成**：尚未实测，是开放招募方向。
- **视觉原型**：Qwen3.5 视觉 12 层原型仍有数值超差，未收口。
- **PC、信创与更多平台**：NVIDIA、AMD、Intel、摩尔线程、国产信创、MediaTek、Apple（Core ML/MLX/Metal）以及 NPU/边缘加速器的软件栈地图见 [HARDWARE.md](HARDWARE.md)；这些平台目前均为待外部实测/贡献，不代表已验证。

### 设备
- 小米 Mi 5C（Android 7.1，约 2.8GB RAM，CPU）
- 华为 MatePad（Kirin 820，Android 10，约 5.9GB RAM）
- 小米 MIX Flip（型号 2405CPX3DC，Snapdragon 8 Gen 3，Adreno 750，Android 17，约 11.4GB RAM）
- x86 测试机：b（Intel i5-10210U，无 NVIDIA GPU）、C340（4GB RAM）

### 最需要的帮助
- **Android / GPU / NPU 移植**：ONNX / MNN / llama.cpp / QNN / HiAI 的最小可运行 demo
- **更多模态的 benchmark**：LLM、VLM、图像、视频、OCR 的速度、内存、温度和功耗
- **模型转换与轻量化**：ONNX、INT8、GGUF、QNN/HiAI 转换和精度对比
- **合法测试集**：CC0 / 自录 / 明确许可的多模态数据
- **小规模 GPU / 云算力验证**、文档、翻译与许可证审计

### 如何参与：各自发 Release，Hugging Face 可选
1. 在**你自己的 GitHub 仓库**发布 Release，无需申请我们的仓库写权限。
2. 有模型权重、数据集或在线试玩时可选使用 Hugging Face；只使用已有模型就直接链接原模型页。
3. 在仓库默认分支放 `.local-ai-lab.json`（模板见 [示例](.local-ai-lab.example.json)），并给仓库添加 topic `local-ai-lab`；GitHub Actions 会自动更新 [INDEX.md](INDEX.md)，无需 PR、Issue 或写权限（见 [AUTOMATION.md](AUTOMATION.md)）。
4. 清单写清名称、类型、设备、许可证、是否真机测试、已知问题；Hugging Face 链接可选。也可选择提交 PR 手工补充。

### 边界与署名
- 不发布未授权角色权重、音色克隆、番剧/游戏原始录音或字幕；不把第三方基准说成自己的实测。
- 非官方项目，与 BanG Dream!、Love Live! 及任何权利方无关；不要商用或冒充真人。
- 原创文档与模板采用 MIT 许可证；第三方模型、数据和代码遵循各自许可证。
- 本项目的说明、模板和调查资料由 **DeepSeek** 协助撰写与整理。

最新发布见 [GitHub Releases](https://github.com/1010at/local-ai-lab/releases)；国内也可从 [Gitee 发行版](https://gitee.com/aqoursliellas/local-ai-lab/releases) 下载（附件由 GitHub Actions 自动同步）。

## English

### What is this?
`local-ai-lab` is an open, community-built project exploring **offline, low-heat AI on phones and tablets**: ASR, TTS/VITS, LLMs/VLMs, image and video generation, OCR, and mobile NPU/GPU acceleration on Kirin, Snapdragon, and other SoCs.

### Current status
- **Voice (ASR/TTS/VITS):** several models tested on CPU; ordinary speech mostly works, but names, proper nouns, and songs with accompaniment remain unreliable. Low-heat on-device execution is not yet validated. See [VOICE.md](VOICE.md).
- **Local LLMs:** on Xiaomi MIX Flip, an app benchmark for `qwen2.5-0.5b-q4.gguf` measured 31.51 tok/s, 154.5 ms time-to-first-token, and 895 ms total; Mi 5C measured 6.24 tok/s. GPU/NPU backend switching has not been validated.
- **NPU research:** studies and per-layer/hybrid microbenchmarks exist for Kirin 820 (HiAI) and Snapdragon 8 Gen 3 (QNN HTP), but this is **not yet an end-to-end feature in the app**. See [RESEARCH.md](RESEARCH.md).
- **Image generation:** no verified image generated yet; MNN Diffusion 0.8.3 crashed while loading on Android, and the LocalDream test was not completed.
- **OCR and video generation:** not yet tested; open for contributors.
- **Vision prototype:** a 12-layer Qwen3.5 vision prototype still had numerical tolerance failures; not finalized.
- **PC, domestic compute, and more platforms:** see [HARDWARE.md](HARDWARE.md) for a software-stack map of NVIDIA, AMD, Intel, Moore Threads, Chinese domestic compute, MediaTek, Apple (Core ML/MLX/Metal), and NPU/edge accelerators. None of these platforms has been measured here; contributions welcome.

### Devices
- Xiaomi Mi 5C (Android 7.1, ~2.8 GB RAM, CPU)
- Huawei MatePad (Kirin 820, Android 10, ~5.9 GB RAM)
- Xiaomi MIX Flip (model 2405CPX3DC, Snapdragon 8 Gen 3, Adreno 750, Android 17, ~11.4 GB RAM)
- x86 test hosts: `b` (Intel i5-10210U, no NVIDIA GPU) and C340 (4 GB RAM)

### Help wanted
- **Android / GPU / NPU ports:** minimal working demos using ONNX, MNN, llama.cpp, QNN, or HiAI.
- **Benchmarks across modalities:** LLM, VLM, image, video, OCR — latency, memory, temperature, and power.
- **Model conversion and compression:** ONNX, INT8, GGUF, QNN/HiAI with accuracy comparisons.
- **Legal test data:** CC0, self-recorded, or clearly licensed multimodal data.
- **Small GPU/cloud reproductions**, docs, translations, and license audits.

### How to contribute: your own Release, Hugging Face optional
1. Publish a Release in **your own GitHub repository**; no write access to this repo is needed.
2. Use Hugging Face for weights, datasets, or demos when appropriate; link to existing upstream models instead of re-uploading them.
3. Add `.local-ai-lab.json` to your default branch (template: [example](.local-ai-lab.example.json)) and set your repo topic to `local-ai-lab`. GitHub Actions will update [INDEX.md](INDEX.md) automatically — no PR, Issue, or write access required (see [AUTOMATION.md](AUTOMATION.md)).
4. Include name, type, devices, license, device-tested status, and known issues; Hugging Face link is optional. Manual PRs are still welcome.

### Boundaries and credit
- Do not post unlicensed character weights, voice clones, raw anime/game recordings, or subtitles. Do not present someone else's benchmark as your own measurement.
- Unofficial project; not affiliated with BanG Dream!, Love Live!, or any rights holder. Do not use it commercially or to impersonate real people.
- Original docs and templates are MIT-licensed; third-party models, data, and code keep their own licenses.
- Explanatory texts, templates, and research notes were prepared with assistance from **DeepSeek**.

Latest release: [GitHub Releases](https://github.com/1010at/local-ai-lab/releases) · [Gitee Releases](https://gitee.com/aqoursliellas/local-ai-lab/releases). Release assets are synced automatically from GitHub.

## 日本語

### これは何か
`local-ai-lab` は、スマートフォンやタブレットで **オフライン・低発熱の AI を動かす**ための公開コミュニティプロジェクトです。ASR、TTS/VITS、LLM/VLM、画像・動画生成、OCR、そして Kirin・Snapdragon などのモバイル NPU/GPU 研究を扱います。

### 現在の状況
- **音声（ASR/TTS/VITS）**：複数モデルを CPU で実測。通常の文章はおおむね扱えますが、人名・固有名詞・伴奏付きの歌はまだ不安定です。端末上の低発熱動作は未検証です。[VOICE.md](VOICE.md) を参照してください。
- **ローカル LLM**：Xiaomi MIX Flip のアプリ内ベンチマークで `qwen2.5-0.5b-q4.gguf` は 31.51 tok/s、初回トークン 154.5ms、合計 895ms。Mi 5C は 6.24 tok/s。GPU/NPU バックエンド切替は未検証です。
- **NPU 研究**：Kirin 820（HiAI）と Snapdragon 8 Gen 3（QNN HTP）について調査と層単位・ハイブリッド推論のマイクロベンチマークがあります。ただし **アプリで動くエンドツーエンド機能ではありません**。[RESEARCH.md](RESEARCH.md) を参照してください。
- **画像生成**：検証済みの生成画像はまだありません。MNN Diffusion 0.8.3 は Android で読み込み時にクラッシュし、LocalDream のテストも完了していません。
- **OCR・動画生成**：未検証で、協力者を募集しています。
- **視覚プロトタイプ**：Qwen3.5 視覚 12 層プロトタイプは数値誤差が許容範囲を超えており、未完成です。
- **PC・中国国産・その他のプラットフォーム**：NVIDIA、AMD、Intel、Moore Threads、中国国産、MediaTek、Apple のソフトウェアスタックは [HARDWARE.md](HARDWARE.md) を参照してください。これらは外部の実測・貢献待ちで、当プロジェクトでは未検証です。

### 端末
- Xiaomi Mi 5C（Android 7.1、RAM 約 2.8GB、CPU）
- Huawei MatePad（Kirin 820、Android 10、RAM 約 5.9GB）
- Xiaomi MIX Flip（型番 2405CPX3DC、Snapdragon 8 Gen 3、Adreno 750、Android 17、RAM 約 11.4GB）
- x86 テスト機：`b`（Intel i5-10210U、NVIDIA GPU なし）、C340（RAM 4GB）

### 募集している協力
- **Android / GPU / NPU 移植**：ONNX、MNN、llama.cpp、QNN、HiAI を使った最小の動作デモ
- **各モダリティのベンチマーク**：LLM、VLM、画像、動画、OCR の処理時間・メモリ・温度・消費電力
- **モデル変換と軽量化**：ONNX、INT8、GGUF、QNN/HiAI 変換と精度比較
- **権利上利用できるテストデータ**：CC0、自作録音、明確な許諾のあるマルチモーダルデータ
- **小規模な GPU / クラウド検証**、文書、翻訳、ライセンス確認

### 参加方法：各自の Release、Hugging Face は任意
1. **ご自身の GitHub リポジトリ**で Release を公開してください。当リポジトリの書き込み権限は不要です。
2. 重み・データセット・デモには必要に応じて Hugging Face を使えます。既存モデルは再アップロードせず元ページへリンクしてください。
3. リポジトリのデフォルトブランチに `.local-ai-lab.json` を置き（[サンプル](.local-ai-lab.example.json)）、リポジトリの topic を `local-ai-lab` に設定してください。GitHub Actions が [INDEX.md](INDEX.md) を自動更新します。PR・Issue・書き込み権限は不要です（[AUTOMATION.md](AUTOMATION.md)）。
4. 名前、種類、端末、ライセンス、実機検証の有無、既知の問題を記載してください。Hugging Face リンクは任意です。手動 PR も歓迎します。

### ルールとクレジット
- 再配布許諾のないキャラクターモデル、ボイスクローン、アニメ・ゲームの元音声・字幕を投稿しないでください。他人のベンチマークを自分の実測として載せないでください。
- BanG Dream!、Love Live! およびその権利者とは無関係です。商用利用や実在人物へのなりすましに使わないでください。
- 当リポジトリの独自文書・テンプレートは MIT ライセンスです。第三者のモデル・データ・コードは各ライセンスに従います。
- 説明文、テンプレート、調査資料は **DeepSeek** の支援を受けて作成・整理しました。

最新リリース：[GitHub Releases](https://github.com/1010at/local-ai-lab/releases) · [Gitee Releases](https://gitee.com/aqoursliellas/local-ai-lab/releases)（添付ファイルは GitHub Actions から自動同期）

## 한국어

### 소개
`local-ai-lab`는 휴대폰과 태블릿에서 **오프라인·저발열 AI를 실행**하기 위한 공개 커뮤니티 프로젝트입니다. ASR, TTS/VITS, LLM/VLM, 이미지·동영상 생성, OCR, 그리고 Kirin·Snapdragon 등 모바일 NPU/GPU 연구를 다룹니다.

### 현재 상태
- **음성(ASR/TTS/VITS):** 여러 모델을 CPU에서 실측했습니다. 일반 문장은 대체로 처리되지만 인명·고유명사와 반주가 있는 노래는 아직 불안정합니다. 기기 내 저발열 동작은 미검증입니다. [VOICE.md](VOICE.md)를 참고하세요.
- **로컬 LLM:** Xiaomi MIX Flip 앱 벤치마크에서 `qwen2.5-0.5b-q4.gguf`는 31.51 tok/s, 첫 토큰 154.5ms, 총 895ms를 기록했습니다. Mi 5C는 6.24 tok/s입니다. GPU/NPU 백엔드 전환은 미검증입니다.
- **NPU 연구:** Kirin 820(HiAI)과 Snapdragon 8 Gen 3(QNN HTP) 조사 및 레이어별·하이브리드 추론 마이크로벤치마크가 있습니다. 그러나 **앱에서 실행되는 종단 간 기능은 아닙니다.** [RESEARCH.md](RESEARCH.md)를 참고하세요.
- **이미지 생성:** 검증된 생성 이미지는 아직 없습니다. MNN Diffusion 0.8.3은 Android 로딩 중 충돌했고 LocalDream 테스트는 완료되지 않았습니다.
- **OCR·동영상 생성:** 아직 테스트하지 않았으며 기여자를 모집합니다.
- **비전 프로토타입:** Qwen3.5 비전 12레이어 프로토타입은 수치 허용 오차를 초과해 완성되지 않았습니다.
- **PC·중국 국산·기타 플랫폼:** NVIDIA, AMD, Intel, Moore Threads, 중국 국산 컴퓨팅, MediaTek, Apple의 소프트웨어 스택은 [HARDWARE.md](HARDWARE.md)를 참고하세요. 이 플랫폼들은 외부 실측과 기여가 필요하며 현재 검증되지 않았습니다.

### 기기
- Xiaomi Mi 5C(Android 7.1, RAM 약 2.8GB, CPU)
- Huawei MatePad(Kirin 820, Android 10, RAM 약 5.9GB)
- Xiaomi MIX Flip(모델 2405CPX3DC, Snapdragon 8 Gen 3, Adreno 750, Android 17, RAM 약 11.4GB)
- x86 테스트 호스트: `b`(Intel i5-10210U, NVIDIA GPU 없음), C340(RAM 4GB)

### 도움이 필요한 부분
- **Android / GPU / NPU 이식:** ONNX, MNN, llama.cpp, QNN, HiAI를 이용한 최소 동작 데모
- **다양한 모달리티 벤치마크:** LLM, VLM, 이미지, 동영상, OCR의 지연 시간·메모리·온도·전력
- **모델 변환 및 경량화:** ONNX, INT8, GGUF, QNN/HiAI 변환과 정확도 비교
- **권리상 재배포 가능한 테스트 데이터:** CC0, 직접 녹음, 명확한 허가가 있는 멀티모달 데이터
- **소규모 GPU / 클라우드 실험**, 문서, 번역, 라이선스 검토

### 참여 방법: 각자 Release, Hugging Face는 선택
1. **자신의 GitHub 저장소**에 Release를 공개해 주세요. 이 저장소의 쓰기 권한은 필요 없습니다.
2. 가중치·데이터셋·데모에는 필요할 때 Hugging Face를 사용할 수 있습니다. 기존 모델은 다시 올리지 말고 원래 페이지로 연결해 주세요.
3. 저장소 기본 브랜치에 `.local-ai-lab.json`을 추가하고(예시: [example](.local-ai-lab.example.json)) 저장소 topic을 `local-ai-lab`으로 설정하세요. GitHub Actions가 [INDEX.md](INDEX.md)를 자동으로 갱신합니다. PR·Issue·쓰기 권한은 필요 없습니다([AUTOMATION.md](AUTOMATION.md)).
4. 이름, 유형, 기기, 라이선스, 실기기 테스트 여부, 알려진 문제를 적어 주세요. Hugging Face 링크는 선택입니다. 수동 PR도 환영합니다.

### 경계와 크레딧
- 재배포 허가가 없는 캐릭터 모델, 음성 클론, 애니메이션·게임 원본 음성·자막을 올리지 마세요. 다른 사람의 벤치마크를 자신의 실측으로 제시하지 마세요.
- BanG Dream!, Love Live! 및 그 권리자와 무관합니다. 상업적 이용이나 실제 인물 사칭에 사용하지 마세요.
- 이 저장소의 자체 문서와 템플릿은 MIT 라이선스입니다. 제3자 모델·데이터·코드는 각자의 라이선스를 따릅니다.
- 설명문, 템플릿, 조사 자료는 **DeepSeek**의 도움을 받아 작성·정리했습니다.

최신 릴리스: [GitHub Releases](https://github.com/1010at/local-ai-lab/releases) · [Gitee Releases](https://gitee.com/aqoursliellas/local-ai-lab/releases) (첨부 파일은 GitHub Actions에서 자동 동기화)