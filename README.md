# OPD 实验交接仓库

[云端下载、开工语和 tmux 顺序](transfer_codex/README.md) · [本轮现状快照](others/NEXT.md)

这份指南给 Windows 本机的发布 agent 使用。每次从源项目重新判断本轮内容。仓库快照可能滞后，不能据此决定下一包。发布到 GitHub 后停止，云端操作由研究者另行安排。

## 直接复制给 agent 的 Prompt

```text
请读取 D:\Code\transfer2byd\README.md，按其中的发布流程实际执行一次“再次提交”，不要只给计划。以 D:\Code\CLAUDE\workspace\paper\p01-opd-teacher\Transfer2byd\NEXT.md 最新正文为准，核对全队列、实验包、外部开工语和包内 tmux 会话，同步最新 NEXT.md 与 Transfer2google 数据包，更新 transfer_codex\README.md。已授权检查并提交整个 D:\Code\transfer2byd 仓库的安全变更，包含 others\2Gemini，直接推送 heming-666666/transfer2byd 的 main，大文件可发新 Release。保留历史，跳过已上传环境，不启动云端实验。提交前说明范围，完成后验证三个提交号一致，给我提交链接、数据包、下一步该贴的 Prompt 和会话名，以及未完成项。若没有变化，核验远端后如实报告，不造空提交。
```

## 1. 确认源和目标

在 PowerShell 中定位。源目录只读，输出只写入目标仓库。遵守工作区及子目录适用的 AGENTS.md。

```powershell
$project = 'D:\Code\CLAUDE\workspace\paper\p01-opd-teacher'
$src = Join-Path $project 'Transfer2byd'
$data = Join-Path $project 'Transfer2google'
Set-Location -LiteralPath 'D:\Code\transfer2byd'
git rev-parse --show-toplevel
git remote -v
git status -sbuall
git diff --stat
git diff --cached --stat
git fetch origin main
git rev-list --left-right --count HEAD...origin/main
```

确认当前分支是 main，origin 指向 heming-666666/transfer2byd，检查嵌套仓库及原有改动。逐条检查退出码。比较结果左列为本地独有提交，右列为远端独有提交。远端领先时先核查差异，能安全快进才快进。分叉、同名文件有未提交编辑或冲突时保留双方内容，不能安全合并就报告。禁止强推、清理工作区或丢弃修改。

## 2. 从原始 NEXT.md 建立本轮清单

1. 读取 $src\NEXT.md 的索引、给 agent 的说明、正文“刚改的”、进度一览及第一至四、八、十二节。按标题定位，章节可能移动。页首日期可能较旧。第十六节和 NEXT-archive.md 是历史。把现状表原样复制到 [others/NEXT.md](others/NEXT.md)，用 Get-FileHash 比较源和副本。
2. 对照立即操作、完整排期、已封文件清单和禁用清单。逐包记录版本、状态、前置条件、截止时间、ZIP、字节数、SHA-256、开工语。包括后续已放行包和备用包，明确备用触发条件。已回传、作废、暂停和未封包不列为可启动。已运行和排队的标明勿重复贴。遇到矛盾先找最新明确裁决，仍无法判定就标为待确认，不自行放行。
3. 从 $src 原名复制放行 ZIP 到 transfer_codex/。核对源、目标及清单哈希和大小，使用 Python zipfile.ZipFile.testzip() 检查全部成员，返回 None 才通过。读取归档内路径以 probe/主窗开工语.md 结尾的文件，取“tmux 会话（SES）”实际值，不能靠版本拼接。
4. 从 $src 取对应的外部 start-<ZIP去掉扩展名>.md，原文同步为 transfer_codex/prompt-<含v的版本>.md。例：start-v10.49.5-20270104.md 对应 prompt-v10.49.5.md。每轮逐份比哈希，即使 ZIP 没变也可能重排了 AHEAD。检查前置包和等待条件。包内文件仅供核对，不能替代外部开工语。缺件或校验失败时不要用旧包顶替。

## 3. 同步最新回传数据

读取 $data\ZIPS.tsv，按打包时刻找“在目录”为“是”的最新记录，与实际 ZIP 列表和修改时间交叉核对。若出现更新但未登记的包、最新包缺失或记录不符，先查明原因，不静默回退。

- 核对文件字节、SHA-256、归档条目数、全部成员 CRC，以及归档内 Transfer2google/INDEX.tsv 原始字节的 SHA-256。
- 检查 Transfer2google/SCRUB-REPORT.tsv 的“判读”列，要求阻断为零。核查可疑项，未知判读不能直接放行。避免在报告里输出敏感原文。
- 原名复制到 others/ 并复核哈希。保留历史数据包。该包仅供分析，不进入云端 raw-zip。

## 4. 刷新云端 README

每轮复核并更新 [transfer_codex/README.md](transfer_codex/README.md)。本页是长期流程，当前队列只维护在云端 README。

- 首屏写明依据时间、正在跑和已排队的包、下一步何时贴哪份 Prompt。时间注明时区，跨日和夏令时按实际日期换算。
- 按执行顺序列出 ZIP 相对链接、字节数、真实 tmux 会话名、贴入时机和截止时间、可复制的全文链接。写清条件分支、空间、模型保留、回传目录、正式卷和补充卷要求。未封包单列。
- 指明缺少的 ZIP 原名放到 /data/<user>/paper/opd/raw-zip/，校验后按开工语操作。通常一跑一等，先用 tmux ls 查重，再在对应主窗粘贴整份 Raw 文本。以当前 NEXT.md 的特殊安排为准。
- 更新 SHA-256 校验块、最新数据包链接、大小、条目数和哈希。保留仍适用的环境 Release 链接，不重复上传已有环境。检查每个本地链接和表格逐行对应关系，核对 Prompt 内容及归档内 SES。不要把计划时间写成实际完成时间。

## 5. 整仓发布与验收

提交前再次检查源 NEXT.md 哈希、最新 ZIPS.tsv 记录及各开工语。如有变化，重新同步受影响内容。检查 git status -sbuall、已暂存和未暂存差异、未跟踪文件及压缩包内容，向用户说明来源、增删范围和风险。覆盖 others/2Gemini/ 及其他目录。整仓授权不包括泄露凭据、强行加入忽略文件或删除历史包。

普通 Git 超限文件不要先提交进 Git 历史。对获准的大文件使用新 Release，记录标签、文件名、大小、SHA-256 和链接，验证远端资产。必要时分卷并提供合并、校验命令。保留本地原件。若有仅发 Release 的文件或敏感项，改用明确路径暂存，核查已有暂存区，说明例外。对新 Release 可先确定唯一标签，提交说明后以该提交为目标发布，发布失败时报告缺失资产。

全部变更均适合普通 Git 时，按下列顺序执行。每步失败即暂停下游步骤。检查暂存差异后再提交，提交说明换成本轮实际内容。

```powershell
git add -A
git diff --cached --stat
git diff --cached --check
git diff --cached --name-status
git commit -m "同步本轮实验排期、开工语和回传数据"
git push origin HEAD:main
git fetch origin main
git rev-parse HEAD
git rev-parse '@{u}'
git ls-remote origin refs/heads/main
git status -sbuall
```

没有暂存变化就跳过 commit，仍需核实是否有已授权但未推送的提交。SSH 不通时可用已有 GitHub 登录通过同仓库 HTTPS 地址临时推送和查询，抓取时明确更新 refs/remotes/origin/main。不要改全局配置或打印凭据。最终要求 HEAD、上游、远端 main 的完整 SHA 一致，另查工作区残留和 Release 资产。

回复时给出提交链接、文件变化、数据包名、执行顺序、下一份 Prompt 链接和 tmux 名，说明校验结果、未推送项及原因。区分 GitHub 已发布和云端已运行。历史版本可在对应 Git 提交查看。
