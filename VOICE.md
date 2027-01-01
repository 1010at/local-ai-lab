# Voice track — ASR / TTS / VITS

**Offline, low-heat voice tooling & open benchmarks**   
**离线、低发热语音工具链与公开基准**   
_Part of [local-ai-lab](README.md) · Unofficial community project · 非官方社区项目_

[中文](#中文) | [English](#english) | [日本語](#日本語) | [한국어](#한국어)

> This repository is an index, template set, and benchmark protocol only. It does **not** host raw anime/game recordings, subtitles, or unlicensed character weights.  
> 本仓库只做导航、模板和评测协议，不托管原始番剧/游戏录音、字幕或未授权角色权重。

## 中文

### 这是什么
我们想把语音识别（ASR）和语音合成（TTS/VITS）在手机、平板上做到真正可用，并把耗时、内存和发热变成可复现的数据。

这是一个**公开共建索引**：欢迎任何人用自己的 GitHub 仓库发布 Release，再把链接加进 [INDEX.md](INDEX.md)。不需要把成果交给我们托管，也不需要仓库写权限。

### 当前进展（截至 2027-01-01）
- 测试设备：b（i5-10210U，无 NVIDIA GPU）、C340（4GB RAM）、小米 Mi 5C（2.8GB）、华为 MatePad（Kirin 820）、小米 MIX Flip（Snapdragon 8 Gen 3，约 11.4GB）。语音模型在手机/平板上的端侧低发热运行**尚未验证**。
- ASR 已实测：SenseVoice、Whisper small / large-v3-turbo、Qwen3-ASR-0.6B、Kotoba-Whisper v2.0-faster、Anime-Whisper faster、Fun-ASR-MLT-Nano。普通语音基本可用，但人名/专名经常识别错；带伴奏歌曲仍会失败或幻觉。**ASR 输出不能当作发音正确或训练标签的标准答案。**
- TTS/VITS 已实测（均为 x86 CPU 结果）：Qwen3-TTS BanG Dream `ournotes` 分支（74 个声线）在 b 上生成 4.56 秒音频约 56.5 秒；BangStarlight Bert-VITS2 的户山香澄生成 3.83 秒音频约 6.9 秒。这些都不是已验证的手机低功耗方案。
- 公开模型的来源、版本和许可证可能变化；请以原模型页为准。本仓库不保存模型权重。

### 最需要的帮助
- **Android 移植**：把 Qwen3-ASR-0.6B GGUF 或 VITS ONNX 模型接进 Android demo（MNN / llama.cpp / ONNX Runtime 均可）。
- **真机评测**：在 Mi 5C、MatePad、MIX Flip 上按 [模板](templates/BENCHMARK.md) 记录冷/热启动、耗时、峰值内存、温度；注明系统版本和频率/限流条件。
- **模型转换与压缩**：ONNX、INT8、GGUF 转换，报告与原模型的对比及已知损失。
- **合法测试集**：CC0、自录或明确许可的日语音频 + 人工校对文本；不要用番剧/游戏原声。
- **小规模 GPU / 云算力验证**：愿意按脚本复现并公开日志的人；不需要交出账号。
- **文档、翻译、许可证核对和问题复现**。

### 如何参与共建：各自发 Release，Hugging Face 可选
1. 在**你自己的 GitHub 仓库**发布 Release，放工具、APK、脚本、说明和测试记录。无需向我们申请写权限。
2. 需要放**模型权重、数据集或在线试玩**时，再考虑 Hugging Face（Model / Dataset / Space）。如果只是使用已有模型，请链接到原模型页，不要重复上传。
3. Fork 本仓库，在 [INDEX.md](INDEX.md) 的表格新增一行，提交 Pull Request。你不需要在这里读或处理 Issue。
4. 每个条目写清：名称、类型、适用设备、GitHub Release、Hugging Face（可选）、许可证/来源、是否真机测试、已知问题。

### 边界与署名
- 不发布番剧/游戏原始录音、字幕，不发布没有明确再分发许可的角色权重或音色克隆。
- 在 Hugging Face 上公开可见，不等于允许再分发。请保留上游链接、许可证、版本/哈希和必要授权。
- 本项目与 BanG Dream!、Love Live! 等权利方无关，不冒充官方或声优；请勿商用或用于冒充真人。
- 本仓库的原创文档和模板使用 MIT 许可证（见 [LICENSE](LICENSE)）；第三方模型、数据和代码遵循它们各自的许可证。
- 本项目的说明、模板和调查资料由 **DeepSeek** 协助撰写与整理。

### 浏览方式
看 [最新 Release](https://github.com/1010at/local-ai-lab/releases) 下载共建工具包；社区项目请从 [INDEX.md](INDEX.md) 进入各贡献者的 Release 或 Hugging Face 页面。

## English

### What is this?
`local-ai-lab` is an unofficial community project working toward **usable offline ASR and TTS/VITS on phones and tablets**, with reproducible data for latency, memory, and heat.

It is a **community index**: publish your work in your own GitHub repository as a Release, then add a link in [INDEX.md](INDEX.md). We do not need write access to your repo, and you do not need to hand over your files to us.

### Current status (as of 2027-01-01)
- Devices available for testing: host `b` (Intel i5-10210U, no NVIDIA GPU), C340 (4 GB RAM), Xiaomi Mi 5C (2.8 GB), Huawei MatePad (Kirin 820), and Xiaomi MIX Flip (Snapdragon 8 Gen 3, ~11.4 GB RAM). Low-heat **on-device** execution is **not yet validated**.
- ASR tested: SenseVoice, Whisper small / large-v3-turbo, Qwen3-ASR-0.6B, Kotoba-Whisper v2.0-faster, Anime-Whisper faster, and Fun-ASR-MLT-Nano. Ordinary speech is usable; names and proper nouns are frequently misrecognized; songs with accompaniment still fail or hallucinate. **ASR output is not ground truth for pronunciation or training labels.**
- TTS/VITS tested on x86 CPU only: BanG Dream Qwen3-TTS `ournotes` branch (74 voices) produced 4.56 s of audio in about 56.5 s on `b`; BangStarlight Bert-VITS2 for Toyama Kasumi produced 3.83 s in about 6.9 s. Neither has been validated as a low-power phone solution.
- Upstream revisions and licenses may change; check each model page. This repo hosts no model weights.

### Help wanted
- **Android porting**: integrate Qwen3-ASR-0.6B GGUF or a VITS ONNX model into a minimal Android demo (MNN, llama.cpp, or ONNX Runtime).
- **Device benchmarks**: run the [benchmark template](templates/BENCHMARK.md) on Mi 5C, MatePad, and MIX Flip; report cold/warm start, latency, peak RAM, temperature, OS build, and any frequency/power limits.
- **Model conversion**: ONNX / INT8 / GGUF conversions with comparisons and known losses.
- **Legal test sets**: CC0, self-recorded, or clearly licensed Japanese speech with manually verified transcripts. Do not use raw anime/game audio.
- **Small GPU/cloud experiments**: reproduce a documented run and publish logs; never share account credentials.
- **Docs, translations, licensing audits, and reproductions.**

### How to contribute: your own Release, Hugging Face optional
1. Publish a Release in **your own GitHub repository** with code, APK, scripts, instructions, and test records. No write permission to this repo is required.
2. Use Hugging Face (Model / Dataset / Space) when you have **weights, datasets, or a hosted demo**. If you only use an existing model, link to its original page instead of re-uploading it.
3. Fork this repo, add one row to [INDEX.md](INDEX.md), and open a Pull Request. You do not need to read or triage Issues here.
4. Each entry should list: name, type, devices, GitHub Release, Hugging Face (optional), license/source, whether it was tested on a device, and known issues.

### Boundaries and credit
- Do not upload raw anime/game recordings, subtitles, unlicensed character weights, or voice clones without clear redistribution permission.
- Public visibility on Hugging Face is not permission to redistribute. Record upstream links, licenses, revisions/hashes, and required approvals.
- This is not affiliated with BanG Dream!, Love Live!, their rights holders, or voice actors. Do not use it commercially or to impersonate real people.
- Original docs and templates in this repo are MIT-licensed (see [LICENSE](LICENSE)); third-party models, data, and code keep their own licenses.
- The explanatory texts, templates, and research notes were prepared with assistance from **DeepSeek**.

### Browse
See the [latest Release](https://github.com/1010at/local-ai-lab/releases) for the contributor pack. Community projects are listed in [INDEX.md](INDEX.md), with links to each contributor's Release and optional Hugging Face page.

## 日本語

### これは何か
スマートフォンやタブレットで**オフラインの ASR / TTS（VITS）を実用的に動かし、処理時間・メモリ・発熱を再現可能な数値で比べる**ための非公式コミュニティプロジェクトです。

このリポジトリは**公開インデックス**です。成果は各自の GitHub リポジトリで Release として公開し、[INDEX.md](INDEX.md) にリンクを追加してください。権限を渡したり、ファイルをこちらへ預けたりする必要はありません。

### 現在の状況（2027-01-01 時点）
- 検証端末：`b`（Intel i5-10210U、NVIDIA GPU なし）、C340（RAM 4GB）、Xiaomi Mi 5C（2.8GB）、Huawei MatePad（Kirin 820）、Xiaomi MIX Flip（Snapdragon 8 Gen 3、約 11.4GB）。**端末上での低発熱動作はまだ検証していません。**
- 検証済み ASR：SenseVoice、Whisper small / large-v3-turbo、Qwen3-ASR-0.6B、Kotoba-Whisper v2.0-faster、Anime-Whisper faster、Fun-ASR-MLT-Nano。通常の発話はおおむね認識できますが、人名・固有名詞はよく誤ります。伴奏付きの歌声は失敗や幻覚が残ります。**ASR の出力は発音の正解や学習ラベルの正解としては使えません。**
- x86 CPU 上での TTS/VITS 検証：BanG Dream Qwen3-TTS `ournotes` ブランチ（74 声線）は `b` で 4.56 秒の音声を約 56.5 秒で生成。BangStarlight Bert-VITS2 の戸山香澄は 3.83 秒の音声を約 6.9 秒で生成しました。どちらもスマートフォン向けの低消費電力動作は未検証です。
- 公開モデルの版やライセンスは変わる可能性があります。各モデルページを確認してください。当リポジトリは重みをホストしません。

### 募集している協力
- **Android への移植**：Qwen3-ASR-0.6B GGUF や VITS ONNX を最小の Android デモへ統合（MNN / llama.cpp / ONNX Runtime）。
- **実機ベンチマーク**：[テンプレート](templates/BENCHMARK.md) に従い、Mi 5C・MatePad・MIX Flip でコールド/ウォーム起動、処理時間、ピークメモリ、温度、OS 版、周波数/消費電力制限を記録。
- **モデル変換・圧縮**：ONNX / INT8 / GGUF 変換と、元モデルとの比較・既知の劣化の報告。
- **権利上利用できるテストセット**：CC0、自作録音、または明確な許諾のある日本語音声と人手で校正したテキスト。アニメ・ゲームの音声をそのまま使わないでください。
- **小規模な GPU / クラウド検証**：手順を再現し、ログを公開してくださる方。アカウント情報は不要です。
- **ドキュメント、翻訳、ライセンス確認、不具合の再現。**

### 参加方法：各自の Release、Hugging Face は任意
1. **ご自身の GitHub リポジトリ**で Release を公開し、ツール、APK、スクリプト、説明、テスト記録を添えてください。当リポジトリへの書き込み権限は不要です。
2. **重み、データセット、オンラインデモ**がある場合は Hugging Face（Model / Dataset / Space）の利用も検討してください。既存モデルを使うだけなら、再アップロードせず元のページへリンクしてください。
3. 当リポジトリを Fork し、[INDEX.md](INDEX.md) の表に 1 行追加して Pull Request を送ってください。Issues を読む必要はありません。
4. 記入項目：名前、種類、対応端末、GitHub Release、Hugging Face（任意）、ライセンス/出典、実機検証の有無、既知の問題。

### ルールとクレジット
- アニメ・ゲームの元音声や字幕、再配布の許諾がないキャラクターモデル・ボイスクローンは掲載・アップロードしないでください。
- Hugging Face で公開されていることは再配布の許諾を意味しません。上流リンク、ライセンス、版/ハッシュ、必要な許諾を記録してください。
- BanG Dream!、Love Live! およびその権利者・声優とは無関係です。商用利用や本人・キャラクターへのなりすましには使わないでください。
- 当リポジトリの独自文書・テンプレートは MIT ライセンスです（[LICENSE](LICENSE)）。第三者のモデル・データ・コードは各ライセンスに従います。
- 説明文、テンプレート、調査資料は **DeepSeek** の支援を受けて作成・整理しました。

### 見方
[最新の Release](https://github.com/1010at/local-ai-lab/releases) から共同制作キットをダウンロードできます。コミュニティの成果は [INDEX.md](INDEX.md) から各貢献者の Release / Hugging Face ページへ移動してください。

## 한국어

### 소개
휴대폰과 태블릿에서 **오프라인 ASR 및 TTS(VITS)를 실용적으로 실행하고, 처리 시간·메모리·발열을 재현 가능한 수치로 비교**하기 위한 비공식 커뮤니티 프로젝트입니다.

이 저장소는 **공개 인덱스**입니다. 작업물은 각자의 GitHub 저장소에 Release로 공개한 뒤 [INDEX.md](INDEX.md)에 링크를 추가해 주세요. 저장소 쓰기 권한을 넘기거나 파일을 우리에게 맡길 필요는 없습니다.

### 현재 상태 (2027-01-01 기준)
- 테스트 기기: `b`(Intel i5-10210U, NVIDIA GPU 없음), C340(RAM 4GB), Xiaomi Mi 5C(2.8GB), Huawei MatePad(Kirin 820), Xiaomi MIX Flip(Snapdragon 8 Gen 3, 약 11.4GB). **기기 자체에서의 저발열 실행은 아직 검증하지 않았습니다.**
- 테스트한 ASR: SenseVoice, Whisper small / large-v3-turbo, Qwen3-ASR-0.6B, Kotoba-Whisper v2.0-faster, Anime-Whisper faster, Fun-ASR-MLT-Nano. 일반 발화는 대체로 쓸 수 있지만 인명과 고유명사를 자주 틀립니다. 반주가 있는 노래는 여전히 실패하거나 환각을 냅니다. **ASR 출력은 발음의 정답이나 학습 라벨의 정답이 아닙니다.**
- x86 CPU에서만 테스트한 TTS/VITS: BanG Dream Qwen3-TTS `ournotes`(74개 음색)는 `b`에서 4.56초 음성을 약 56.5초에 생성했습니다. BangStarlight Bert-VITS2의 도야마 카스미는 3.83초 음성을 약 6.9초에 생성했습니다. 어느 것도 스마트폰용 저전력 동작은 미검증입니다.
- 공개 모델의 버전과 라이선스는 달라질 수 있으니 원 모델 페이지를 확인해 주세요. 이 저장소는 모델 가중치를 보관하지 않습니다.

### 도움이 필요한 부분
- **Android 이식**: Qwen3-ASR-0.6B GGUF 또는 VITS ONNX 모델을 최소 Android 데모에 통합(MNN / llama.cpp / ONNX Runtime).
- **실기기 벤치마크**: [템플릿](templates/BENCHMARK.md)에 따라 Mi 5C, MatePad, MIX Flip에서 콜드/웜 시작, 처리 시간, 최대 메모리, 온도, OS 빌드, 주파수·전력 제한을 기록.
- **모델 변환 및 경량화**: ONNX / INT8 / GGUF 변환과 원본 모델 대비 결과·알려진 손실 보고.
- **권리상 재배포 가능한 테스트셋**: CC0, 직접 녹음, 또는 명확한 허가가 있는 일본어 음성과 사람이 교정한 텍스트. 애니메이션·게임 원본 음성은 사용하지 마세요.
- **소규모 GPU/클라우드 실험**: 절차를 재현하고 로그를 공개해 주실 분. 계정 정보는 요구하지 않습니다.
- **문서, 번역, 라이선스 검토, 버그 재현.**

### 참여 방법: 각자 Release, Hugging Face는 선택
1. **자신의 GitHub 저장소**에 Release를 만들고 도구, APK, 스크립트, 사용법, 테스트 기록을 올려 주세요. 이 저장소의 쓰기 권한은 필요 없습니다.
2. **가중치, 데이터셋, 온라인 데모**가 있다면 Hugging Face(Model / Dataset / Space)를 사용할 수 있습니다. 기존 모델을 쓸 뿐이라면 다시 올리지 말고 원래 모델 페이지로 연결해 주세요.
3. 이 저장소를 Fork하고 [INDEX.md](INDEX.md) 표에 한 줄을 추가해 Pull Request를 보내 주세요. 여기서 Issues를 읽을 필요는 없습니다.
4. 항목에는 이름, 유형, 지원 기기, GitHub Release, Hugging Face(선택), 라이선스/출처, 실기기 테스트 여부, 알려진 문제를 적어 주세요.

### 경계와 크레딧
- 애니메이션·게임 원본 음성이나 자막, 재배포 허가가 없는 캐릭터 가중치·음성 클론을 올리지 마세요.
- Hugging Face에 공개되어 있다는 사실이 재배포 허가를 뜻하지는 않습니다. 원 출처, 라이선스, 버전/해시, 필요한 승인을 기록해 주세요.
- BanG Dream!, Love Live! 및 그 권리자·성우와 무관한 비공식 프로젝트입니다. 상업적 이용이나 실제 인물·캐릭터 사칭에 사용하지 마세요.
- 이 저장소의 자체 문서와 템플릿은 MIT 라이선스입니다([LICENSE](LICENSE)). 제3자 모델·데이터·코드는 각자의 라이선스를 따릅니다.
- 설명문, 템플릿, 조사 자료는 **DeepSeek**의 도움을 받아 작성·정리했습니다.

### 둘러보기
[최신 Release](https://github.com/1010at/local-ai-lab/releases)에서 공동 제작 키트를 내려받을 수 있습니다. 커뮤니티 프로젝트는 [INDEX.md](INDEX.md)에서 각 기여자의 Release와 선택적 Hugging Face 페이지로 이동하세요.