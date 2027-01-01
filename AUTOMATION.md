# Automated index maintenance / 自动维护导航

这个仓库的社区项目表由 **GitHub Actions 自动刷新**，不需要维护者每次手动改文件，更不需要你提供个人访问令牌。

## 贡献者只需要做三件事
1. 在**你自己的 GitHub 仓库**发布一个正常的 Release（工具、APK、脚本、权重链接、说明均可）。
2. 在仓库默认分支根目录放一个 `.local-ai-lab.json`，格式参照 [示例](.local-ai-lab.example.json)。必填：`name`、`type`、`devices`、`license`、`tested`；可选：`hf`（只接受 `https://huggingface.co/...`）、`issues`。
3. 给你的仓库添加 GitHub topic **`local-ai-lab`**。

完成后无需 PR、无需 Issue、无需向本仓库申请写权限。下一次自动刷新会检查你的仓库：有合法清单和稳定 Release，就会出现在 [INDEX.md](INDEX.md)。

## 自动维护怎么工作
- `.github/workflows/update-index.yml` 每 6 小时（以及手动触发）运行一次。
- 它在公开仓库中搜索 topic `local-ai-lab`，读取对方仓库的 `.local-ai-lab.json` 和最新的正式 Release。
- 只提取名称、类型、设备、Release 链接、可选 Hugging Face 链接、许可、测试状态和已知问题；不下载或执行对方仓库里的代码，不复制模型或音频。
- 脚本过滤无效链接、清理 Markdown 特殊字符、限制字段长度；如果 GitHub API 失败或限流，会中止本次刷新，不会清空已有表格。
- 成功后由 GitHub Actions 使用自动提供的 `GITHUB_TOKEN` 提交 `INDEX.md`；**不需要任何人的个人 token**，也不需要每次设备码。
- 运行成本在公共仓库的标准 GitHub-hosted runner 免费额度内；每 6 小时一次，规模很小时足够。

## 一次性启用（仓库所有者只做一次）
1. 确认仓库 Settings → Actions → General → Workflow permissions 设为 **Read and write permissions**（否则 Action 无法提交）。
2. 把 workflow 提交到 `main`。可以用 GitHub 网页编辑，但首次仍需要一次有写权限的提交。
3. 手动运行一次：Actions → Refresh community index → Run workflow。
4. 以后不用每次授权码。需要停止时在 Actions 页面禁用工作流即可。

## 安全与边界
- 外部清单是**不可信输入**：脚本把它当 JSON 数据读取，不执行其中的代码，不下载 Release 附件；只生成经过清理的 Markdown 链接。
- 只接受 GitHub/Hugging Face 的 https 链接，Hugging Face 只允许 `huggingface.co`；文本字段去除换行并转义表格符号。
- 任何人都可以添加 topic，因此自动发现不是“人工认证”。默认宁缺毋滥：无合法清单或无正式 Release 的仓库会被跳过；如需严格白名单，可在脚本里增加允许仓库列表。
- 发现垃圾/侵权仓库时：移除其 topic 不可控，但可以在脚本加入排除名单或临时关闭自动刷新；不要通过删除整张表来处理。
- 不把 token、账号、设备序列号写进清单；不发布未授权角色权重、音源或字幕。
- 如果以后贡献项目很多，可把发现方式改为手动维护的允许仓库列表，减轻 API 配额与审核压力。

## Local test / 本地测试
```bash
GH_TOKEN=... python scripts/update_index.py
```
需要 `INDEX.md` 中存在 `<!-- AUTO-INDEX:START -->` 和 `<!-- AUTO-INDEX:END -->` 标记。脚本只替换这两个标记之间的表格。

---

## English quick guide
Publish a Release in **your own repo**, add `.local-ai-lab.json` (see example) in the default branch root, and add the topic `local-ai-lab`. No PR, Issue, or write access is required. A scheduled GitHub Action searches that topic, validates the manifest and latest stable Release, then regenerates the table in `INDEX.md` using the repository's built-in `GITHUB_TOKEN`. No personal token is stored. This is automated discovery, not human endorsement; invalid or missing manifests are skipped, links are restricted to GitHub/Hugging Face https URLs, and external code is never executed. To enable it once, allow workflow write permissions and push the workflow; afterwards no repeated authorization is needed.
## Gitee release mirror / Gitee 发行版同步

- Gitee 镜像仓库：<https://gitee.com/aqoursliellas/local-ai-lab>
- Gitee 发行版：<https://gitee.com/aqoursliellas/local-ai-lab/releases>
- GitHub Actions 工作流 `.github/workflows/sync-gitee-release.yml`：在 GitHub Release 发布（`release: published`）时，自动在 Gitee 创建同 tag 的发行版并上传 GitHub Release 附件；也可手动触发并指定 tag。
- 同步脚本：`scripts/sync_gitee_release.py`。它是幂等的：已有 Gitee 发行版会复用，已上传的同名附件会跳过。
- 配置：GitHub 仓库 Secret `GITEE_TOKEN`（只保存在 Actions Secrets 中，不放仓库/文档）；owner 与 repo 写在 workflow 的 env 中。Gitee 令牌需要 `projects` 权限。
- 令牌轮换：在 Gitee 重新生成令牌后，更新 GitHub 仓库的 `GITEE_TOKEN` Secret 即可；不要写入任何提交或日志。
- 仅同步 Release 的发行版信息和附件，不同步 GitHub Issues/Discussions；文档/代码同步由 Gitee 的仓库镜像负责。


## Gitee 代码镜像自动同步 / Code mirror
- 工作流 `.github/workflows/sync-gitee-code.yml` 会在 GitHub `main` 每次更新后，把代码、文档和 tags 推送到 Gitee 仓库。
- 同样使用 GitHub Actions 的加密 Secret `GITEE_TOKEN`，不需要 Gitee 后台拉取设置，也不需要个人每次授权。
- Gitee 仓库地址：<https://gitee.com/aqoursliellas/local-ai-lab>。
- 若 Gitee 令牌失效，更新 GitHub Secret 即可。不要在日志、Issue 或文档里粘贴令牌。

