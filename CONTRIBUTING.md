# Contributing / 参与共建

Thanks for helping! This repository is a navigation index and template set. **You keep ownership of your work.**  
感谢参与！本仓库只做导航和模板，成果仍由你拥有。

## 中文
1. 在自己的 GitHub 仓库发布 Release，放工具、APK、脚本、说明和测试记录。
2. 模型权重/数据集/在线试玩可放 Hugging Face；只使用现有模型就链接原页面，不要重复上传。
3. Fork 本仓库 → 在 [INDEX.md](INDEX.md) 新增一行 → 提交 Pull Request。不要修改别人的行，也不需要在这里开 Issue。
4. 每个链接必须可访问；填写许可证、上游来源、设备、是否真机测试、已知问题。
5. 不要上传无再分发许可的角色模型、音色克隆、番剧/游戏原始录音或字幕；不要放 token、账号、序列号等敏感信息。

## English
1. Publish a Release in **your own GitHub repository** with your tool, APK, scripts, instructions, and test records.
2. Use Hugging Face (Model / Dataset / Space) for weights, datasets, or demos when appropriate. Link to existing upstream models instead of re-uploading them.
3. Fork this repo, add one row to [INDEX.md](INDEX.md), and open a Pull Request. Do not edit other rows; you do not need to open an Issue here.
4. Every link must work. Include license, upstream source, devices, device-tested status, and known issues.
5. Do not submit unlicensed character weights, voice clones, raw anime/game recordings, or subtitles. Remove tokens, credentials, serial numbers, and private data.

## 日本語
1. **ご自身の GitHub リポジトリ**に Release を作り、ツール、APK、スクリプト、説明、テスト記録を添えてください。
2. 重み・データセット・デモは必要に応じて Hugging Face を使います。既存モデルは再アップロードせず元ページへリンクしてください。
3. このリポジトリを Fork し、[INDEX.md](INDEX.md) に 1 行追加して Pull Request を送ってください。他の行は変更せず、Issue は開かなくて構いません。
4. リンクが有効であること、ライセンス、上流の出典、端末、実機検証の有無、既知の問題を記載してください。
5. 再配布の許諾がないキャラクターモデル、ボイスクローン、アニメ・ゲームの元音声・字幕は投稿しないでください。トークン、認証情報、シリアル番号などの個人情報も含めないでください。

## 한국어
1. **자신의 GitHub 저장소**에 Release를 만들고 도구, APK, 스크립트, 사용법, 테스트 기록을 올려 주세요.
2. 가중치·데이터셋·데모는 필요할 때 Hugging Face를 사용하세요. 기존 모델은 다시 올리지 말고 원래 페이지로 연결하세요.
3. 이 저장소를 Fork하고 [INDEX.md](INDEX.md)에 한 줄을 추가해 Pull Request를 보내 주세요. 다른 행은 수정하지 말고, 여기에 Issue를 만들 필요도 없습니다.
4. 링크가 실제로 열리는지 확인하고 라이선스, 원 출처, 기기, 실기기 테스트 여부, 알려진 문제를 적어 주세요.
5. 재배포 허가가 없는 캐릭터 모델, 음성 클론, 애니메이션·게임 원본 음성·자막을 올리지 마세요. 토큰, 계정 정보, 일련번호 등 민감한 정보도 제거해 주세요.

## Areas / 覆盖方向

- **Voice:** ASR, TTS/VITS, wake word
- **LLM / VLM / vision:** local inference, multimodal prototypes, quantization
- **Image / video generation:** diffusion or other models, with honest pass/fail results
- **OCR:** local text recognition, document / scene understanding
- **Devices & accelerators:** Kirin / Snapdragon / MediaTek / other SoCs, NPU / GPU / CPU benchmarks

Only claim results you measured. Mark untested features as “not tested” and include conditions for every benchmark.

## Checklist for a Pull Request
- [ ] I added or updated only my own row in `INDEX.md`.
- [ ] The GitHub Release and optional Hugging Face links work.
- [ ] License, upstream source, and revision/hash are recorded.
- [ ] I did not upload unauthorized character weights, voice clones, raw anime/game audio, or subtitles.
- [ ] Device-tested claims include device, OS/build, date, and test conditions; otherwise I wrote “not tested”.
- [ ] No tokens, credentials, serial numbers, or private logs are included.

## Questions?
Keep the PR description short and factual. If something is unclear, link to the relevant release notes instead of pasting long logs.