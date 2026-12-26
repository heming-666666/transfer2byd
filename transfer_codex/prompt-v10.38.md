# 主窗开工语（探针包 v10.38；整段发给主窗）

> 用法：整段发给主窗。研究者只管第一节开头那张表里的路径；云端路径以 `probe/paths.json` 为准，不自行改写。第二至六节不在这里重复：照云端已装的 skill 通用骨架 `/data/zxyan/paper/skill/v10.38-20261228/multiagent.md`（开工第一步挪过去后的位置；旧位置 `/data/zxyan/multiagent.md` 留有符号链接）的第二至六节做。
>
> 这是本包唯一的主窗 Prompt。包里的 `skill/P-主窗调用.md`、`skill/P0-怎么开始.md` 只指向这一页（基座那两份写的是基座那一包，照发会去跑基座）。

请使用 multi-agent-orchestrator skill 执行以下任务。

- skill 路径：`/data/zxyan/.claude/skills/multi-agent-orchestrator/SKILL.md`（Claude Code 只在 `~/.claude/skills` 下找 skill，所以它留在原处；开工第一步把它的逐文件哈希存进 `/data/zxyan/paper/skill/v10.38-20261228/`）。**不升级、不降级**：版本必须正好是 `probe/base.json` 的 `skill_version`（`2.5.1`）。
- 优先级照 skill 的 R02：安全硬约束 > 包内 `probe/README.md`、`probe/云端改代码指南.md` 与 `state/manifest.json` > 本开工语 > skill 的其他默认做法。认为某条规则明显不合理时先照做，在汇报第一行写「需要你决定：……（已照规则继续）」。
- 路径前缀：`S=/data/zxyan/.claude/skills/multi-agent-orchestrator/scripts`。

## 开工以前：先做这一节，再看“零”

研究者只把这份文字发给你一次，中间不会再补发别的，夜里也不在旁边。本文写明要停下等研究者的，照停；没写的自己定、接着做，别停下来问。

1. **认版本。**这份开工语只配 `v10.38-20261228.zip`，定稿 2026-12-25 21:39（研究者本机时间），`probe/probe.yaml` 的 sha256 前 12 位是 `292ea3fa3812`。第二节解压以后代码块里会核一次；对不上，就是传上来的 zip 和这份文字不是同一次打的：停下，告诉研究者，不拿别的 zip 代替。
2. **等别的包跑完。**没有别的包在跑，直接做第 3 条。有，就等：每 10 分钟用 `sleep` 等一次，只用只读命令看下面三条；不解压、不装环境、不搬结果、不起任何程序，也不碰那个包的目录、窗口和进程。
   - ① 八张卡都空：`nvidia-smi` 里没有计算进程，每张卡已用显存不到 2 GiB。
   - ② 那个包的任务都收尾了：`python3 -I $S/orchd.py status --td <它的任务目录>`，“== 任务：”那一行里没有 running、reserved。任务目录在 `/data/zxyan/paper/opd/Transfer2byd-unpacked/` 下面，形如 `Transfer2byd-<包名>-unpacked/orch-<包名>`。守护进程（`orchd.py daemon`）、看板和窗口跑完也不会自己退，不算没跑完。
   - ③ 它的正式回传写完了：`/data/zxyan/paper/opd/Transfer2me/Transfer2me-V<版本号>/` 或它的 `md/` 里有 `RETURNED.json`（只有 `RETURNED-clock.json` 不算）。
   - 三条连着两次（隔 10 分钟）都满足就往下做。① 加上 ②、③ 里的任意一条已经满足满 1 小时，也不再等，照样往下做，第一次汇报里写清缺的是哪条、当时看到什么。只有 ① 满足、②③ 都缺，多半是那个包停在一道门上等人：把看到的原样告诉研究者一次，接着等；① 连着满 3 小时、②③ 还是都缺，就不再等，照样往下做，第一次汇报里写清。那个包留下的东西一件都不动。
3. **第一次汇报的第一行**写：包 `v10.38-20261228`，zip 的 sha256 前 8 位（第二节会算），指纹对上没有。研究者拿它和 `NEXT.md` 的表对一眼，就知道是不是最新版。

## 零、写死的云端路径（全部在 `probe/paths.json`，代码只读这张表）

| 用途 | 路径 |
|---|---|
| 实验包 zip | `/data/zxyan/paper/opd/raw-zip/v10.38-20261228.zip` |
| 解压目录（`U`） | `/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.38-20261228-unpacked/` |
| 包（`PKG`，zip 的根目录 `Transfer2byd/`） | `$U/Transfer2byd` |
| 任务目录（`TD`，放在解压目录里） | `$U/orch-v10.38-20261228` |
| 模型 / 数据 / 评测集 | `/data/zxyan/model/`、`/data/zxyan/DATA/`、`/data/zxyan/Benchmark/` |
| 环境根（`OPD_ENVS`）；本包用的环境 | `/data/zxyan/paper/envs`；`/data/zxyan/paper/envs/envs/es-20261202-1/{cuda-12.9,cuda-13.0,eval,slime,verl}` |
| 产物根（`RT`）；本包结果 | `/data/zxyan/opd-runtime`；`/data/zxyan/opd-runtime/results/probe-v10-38/` |
| 正式回传 | `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.38/`（`md/` 是要复制给研究者的分卷，`raw/` 是同一份内容的原始文件） |
| skill 要存的内容 | `/data/zxyan/paper/skill/v10.38-20261228/` |
| 中间产物（用完即删） | `/data/zxyan/paper/tmp/v10.38-20261228/`（`TMP-LOG.json` 记每项的建立与删除时间） |

**Python 分工**：主窗、orchd 以及钉在 `c00` 的平台任务（`P-BASE`、`P-STORE`、`P-RT`、`P-CLEAN` 等，以 `state/manifest.json` 为准）用系统 `python3`（3.10）；实验格由 orchd 用 `/data/zxyan/paper/envs/envs/es-20261202-1/eval/bin/python`（3.12.7）起；训练与生成经 `opd-env-run es-20261202-1/slime`（或 `verl`）。不要自己换解释器。

## 一、环境包（必核，规范 16 第 4.4 节第 9 条）

本实验包与环境包分开。**研究者只给路径，安装由你（主窗）做**，都在起 orchd 之前做完；有格在跑时一律不装。研究者没改下表就用默认值：

| 环境包 | 默认路径 | 核对 |
|---|---|---|
| `Environment`（本包要用） | `/data/zxyan/paper/opd/raw-zip/Environment.zip` | sha256 见下面“标识”第一条 |

本包自己的代码不搭环境，只核对。

- **底环境（必需）**：沿用全量环境包 **`Environment`**（`Environment.zip`，`kind: full`），多半早已装在 `/data/zxyan/paper/envs`。先照下面第 1 条核对；没装就照第 2 条装，装好再核对一次。

底环境的三个标识：
- `Environment.zip` 的 `sha256`：`90adf89444c339d3a11bf8b8836937b4656c145a4c1a1c972671ec1c00c445af`；包内 `MANIFEST.sha256` 的 `sha256`（`manifest_sha256`）：`fe30b0588cefc77f7ea944048d596a46c45ac46158128345ad512bdc201b3788`
- 环境集与规格哈希：`es-20261202-1`，`e941291c3b74`

1. **核对两项，通过即可**（`OPD_ENVS=/data/zxyan/paper/envs`；本节就是全部细则）：
   - `$OPD_ENVS/env-packages.jsonl` 含 `"package": "Environment"`、`"kind": "full"`、上面的 `manifest_sha256`、`"action"` 为 `"install"` 或 `"verify"` 且五环境 `verify` 全 `"ok"`；`$OPD_ENVS/registry.json`（或 `envsets/es-20261202-1/envset.json` + `registry.jsonl`）规格哈希为 `e941291c3b74`；
   - `PATH="$OPD_ENVS/environment-zip/uv-0.13.1:$PATH" "$OPD_ENVS/environment-zip/bootstrap/python/bin/python3.12" -I -B "$OPD_ENVS/environment-zip/runner/scripts/opd-env/envset.py" verify "$OPD_ENVS/envsets/es-20261202-1" --root "$OPD_ENVS"` 五个环境全 `OK`。
2. **没装或缺件时由你装**（第 1 条两项都过就跳过这一条，什么都不装）。登记里没有这一行、或者环境的文件不在：
   ```bash
   cd /data/zxyan/paper/opd/raw-zip && echo "90adf89444c339d3a11bf8b8836937b4656c145a4c1a1c972671ec1c00c445af  Environment.zip" | sha256sum -c \
     && python3 -m zipfile -e Environment.zip . && bash Environment/install.sh --root /data/zxyan/paper/envs
   ```
   选项与说明见解压出来的 `Environment/README.md`。装完把第 1 条再核一遍。下面几种情形停下，连同首个报错告诉我：zip 不在上表的路径（请我给路径）、sha256 不符、装完第二次核对仍不过。**已经装着、但指纹（`manifest_sha256` 或规格哈希）与上面写的不同：绝不覆盖、不重装，停下报告。**verl 层、格解释器与启动层都在这个环境里，照上述五环境原钉，不单独补装、不换解释器。
3. 环境里的 uv 和共用解释器一并核对是否齐全；除上表的环境包以外，不往系统或用户路径安装别的工具。
4. **投机解码的草稿模型由你下载（必需，约 645 MB，研究者不上传）**：在第二节 `layout.py prepare` 报 `ok` 之后、第 0 步进场之前做。v10.35 开工时多半已经下过，三个文件核过就不用再下。
   ```bash
   D=/mnt/icd-sys/zxyan/model/Qwen3-4B-dflash-dpace-b16                 # 正本放对象存储；已经在、核得过，下面就什么都不下
   T=/data/zxyan/paper/tmp/v10.38-20261228/draft; mkdir -p "$D" "$T"      # 先下到本地临时目录，核过再拷
   cat > "$T/draft.sha256" <<'E'
82b738e2eef724c09e1e831718a01d95cce14fdd515bbb65bb5ef6d8cfe67c89  model.safetensors
15cb6f4b3a351ba1e95dfcf751f4bc242b9359457becd9ae142e43a0672a3b1d  config.json
f8074d08eb2f98ef5fa847454926c44977a7f3d5835697a8c866798a074b1dcc  README.md
E
   ( cd "$D" && sha256sum -c "$T/draft.sha256" ) || {
     /data/zxyan/paper/envs/envs/es-20261202-1/slime/bin/python -B -c 'import sys; from huggingface_hub import hf_hub_download as get; [get(sys.argv[2], f, revision=sys.argv[3], local_dir=sys.argv[1]) for f in sys.argv[4:]]' "$T" jgeuter/qwen3-4b-dpace-thinking-b16-alpha0.3 1eaec6ae162f34e9b0699730c57677951d03f7cb model.safetensors config.json README.md
     ( cd "$T" && sha256sum -c draft.sha256 ) && while read -r h f; do      # 缺的补上；读得出、确实不符的才换；核得过的、读不出的都不碰
       if [ ! -e "$D/$f" ]; then cp -n "$T/$f" "$D/$f"
       elif s=$(sha256sum < "$D/$f") && [ "${s%% *}" != "$h" ]; then cp "$T/$f" "$D/$f"; fi
     done < "$T/draft.sha256"
     ( cd "$D" && sha256sum -c "$T/draft.sha256" ); }
   ```
   - 最后三个文件全 `OK` 才算好；目录里多一个 `SHA256SUMS` 没关系。对不上就把那一个重下一次；第二次还不对，停下，把那一行报给我。
   - 云端平时用别的办法下模型的，就用那一种；仓库、版本号和三个 sha256 不能变。下不动也停下，报首个报错。没有这三个文件 `GISO` 不放行，所以不先起 orchd。
5. **第一次汇报**每项一行：底环境写“已有”“装好”或“没成：首个报错”；草稿模型写“已有”“下好”或“没成：首个报错”。

## 二、开工第一步：解压、核路径、整理 skill（起 orchd 之前，主窗里做）

> **信号后端自检（先读）**：本包的底子是已封的重出包 `v10.14.1-20261217`（pidfd 信号后端修复）。开工前自检：从已核路径表的 `python.cell` 取得格解释器绝对路径记为 `PYCELL`，在包根跑 `"$PYCELL" -I -B probe/tests/test_v14_pidfd_reissue.py --case supervisor`，应打印 `PASS v14 pidfd reissue supervisor` 并退出 `0`；不是就停下回报，不起格。
> **新结果根**：本包用新的 `probe-v10-38` 与空的本次回传命名空间。本包不读任何旧结果根；它们可能已经搬去对象存储，不在 `/data` 上是正常的。任何旧结果根都不得手工删除或移动。

```bash
Z=/data/zxyan/paper/opd/raw-zip/v10.38-20261228.zip
U=/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.38-20261228-unpacked
sha256sum "$Z"; mkdir -p "$U" && python3 -m zipfile -e "$Z" "$U/"
PKG=$U/Transfer2byd
sha256sum "$PKG/probe/probe.yaml" | cut -c1-12      # 应为 292ea3fa3812（这份开工语只配它）；不是就停下，告诉研究者
# 清掉旧包留下的覆盖变量（代码只读路径表；设了且与表不同，p0 会判不过）
unset STUDENT_HF V104_STUDENT_HF V104_TEACHER_HF TEACHER_HF_QWEN3_32B STUDENT_REF_LOAD V104_CKPT_OUT PROMPT_DATA \
      V104_PROMPT_DATA V104_FROZEN_DIR V10_EVAL_DIR PROBE_PATHS_FILE PROBE_PATHS_OFF V105_SMALL_SMOKE V104_SMALL_SMOKE \
      V109_EVAL_SMOKE_MAX_NEW OPD_CLOUD_USER_ROOT PROBE_ROOT PROBE_RET_DIR PROBE_TMP \
      OPD_POOL_COPY PROBE_FAKE PROBE_SYNTHETIC OPD_SYNTHETIC
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare            # 先只看计划：status 应为 ok、problems 为空；然后先做第一节第 4 条（草稿模型）和本代码块下面“换包时”那一条，再往下进场
# 第 0 步 进场（用时不计入任何实验计时；说明见 $PKG/probe/stage/README.md）：只把本包路径表点到的模型、数据、题集从 /mnt/icd-sys/ 下本账号目录拷回 /data/ 下原路径，核对通过才往下走
# 首次上云先照 $PKG/probe/stage/FIRST-TRIP.md 做一次性检查（只用专用试验名，不动正式输出），记下通过与否：没通过就不做第六节的出场
# 告警（unknown-key、absent-*、external-link-skipped）把摘要记一笔后继续；必需输入缺失、空间不足、慢速、疑似读到缓存、冲突才停，原样报给我；报结果根已有文件也停下报告，不自己加 --ack-existing-results
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.38-20261228; mkdir -p "$STAGE_RECEIPTS"   # 回执目录：在包解压目录旁、四个数据根之外；进场、出场同用这一个
echo "/data/zxyan/model/Qwen3-4B-dflash-dpace-b16" > "$STAGE_RECEIPTS/extra.txt"   # 草稿模型不在路径表里：下面三条都要带 --extra，测速那条少了它，进场那条就会拒绝
python3 -I -B $PKG/probe/stage/stage.py plan-in     --receipt-dir "$STAGE_RECEIPTS" --extra "$STAGE_RECEIPTS/extra.txt"
python3 -I -B $PKG/probe/stage/stage.py probe-speed --receipt-dir "$STAGE_RECEIPTS" --extra "$STAGE_RECEIPTS/extra.txt"
python3 -I -B $PKG/probe/stage/stage.py in          --receipt-dir "$STAGE_RECEIPTS" --extra "$STAGE_RECEIPTS/extra.txt"   # 通过后（下两行 source 之后）用 probe_run.py note "stage-in …" 只记件数、字节、实测吞吐
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare --apply    # 建目录；~/skill、~/multiagent.md 挪进 paper/skill/v10.38-20261228/（旧位置留符号链接）
source /data/zxyan/paper/tmp/v10.38-20261228/paths.env               # export OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP
export ORCH_BIN=$S/orchd.py
# tmux 的全局环境里还留着上一个包的路径，新开的会话会带进去，p0 就判不过（v10.19.1 真出过）：起 orchd 之前换成本包的
for v in OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP; do eval "tmux set-environment -g $v \"\$$v\""; done; tmux set-environment -gu PROBE_ROOT
tmux show-environment -g | grep -E '^(PROBE_RET_DIR|PROBE_ROOT|PKG|TD)='     # 应只有三行，都指着本包；不是就停下看
df -B1 --output=avail /data | tail -1      # 起 orchd 之前量：至少 235000000000（235 GB）；不够就先照下面“换包时”搬旧结果，还不够就停下告诉我
```

- **换包时：把跑完的旧结果搬走**（研究者 2026-12-22 定：结果不在 `/data` 长留，正本放 `/mnt`，要用时再拉回来）。`/data/zxyan/paper/opd/tools/store/README.md` 在，就照它“换包时”那一节做，没有别的包在跑才做，放在后台、至多 40 分钟。它不在、但 `/data/zxyan/paper/opd/raw-zip/store-tool-20261222.zip` 在：先核 sha256 是 `8b07efd1bc874efdd77dd1908fb81a0659105add68def7bac13f27e62dd9b26c`，对上就 `python3 -m zipfile -e <这个 zip> /data/zxyan/paper/opd/tools/`，照它“第一次用”那一节跑完自检再做；对不上或自检没过就跳过，在第一次汇报里说。两样都不在就跳过。做之前先看 `/data/zxyan/paper/opd/Transfer2me/` 下跑完的旧包：`md/` 里正式回传和补充卷都在、结果目录还在 `/data` 的，就在它的 `MOVE.txt` 末尾加一行那个结果目录名（写法如 `probe-v10-17`）；补充卷还没打的先不加，在第一次汇报里说一句。出错不耽误本包：记下最后 30 行，照常进场。除这个工具以外，不用任何别的办法删 `/data` 上的东西。
- `prepare` 报 `blocked` 时把输出原样报给我，不自己改路径。解压后先完整读一遍 `VERSION`（`v10.38 2026-12-28`）、`probe/README.md` 与 `probe/云端改代码指南.md`，不一致时先告诉我。`probe/README.md` 第 2 节列的任务链若与 `probe/probe.yaml` 不符，停下报告，不按旧表启动。`云端改代码指南.md` 是这一版新写的：小毛病你可以当场修，旧包那套自修复的办法本包不用。
- **tmux 会话**（`SES`）：`paper-v10-38`。

## 三、起 orchd、任务顺序、自修复与 16 小时墙钟时限

- 照骨架第二节跑 `orchd.py init --td $TD --manifest $PKG/state/manifest.json --pkg $PKG --runtime $RT …`，`init` 后立刻登记 `mainguard`：
  ```bash
  NONCE=MG-$(date +%s)-$RANDOM; echo "主窗登记暗号 $NONCE"
  python3 -I $S/mainguard.py register --td $TD --nonce $NONCE --prompt $PKG/probe/主窗开工语.md
  python3 -I $S/mainguard.py status --td $TD
  ```
- **本包只计时，不判质量**：五臂都是我们自己的系统，不跟别家比；六项改动分四组依次加，量每一组省多少墙钟。8K，每次更新 30 题 × 8 答 = 240 条，思考模式、温度 1，每格 2 次预热、8 次计分。细则在 `probe/README.md` 第 1、2 节。
  - `y`（A0）：`\sys`，锁页让出，生成、打分、训练轮流用满八卡，六项改动全关。和 v10.35 的 `y` 逐字相同。
  - `y1`（A1）：加我们自己的三样：打分前向合并小核、分数二进制直传、一张卡写完自己的回答就先去打分。
  - `y2`（A2）：再加一样：学生少算一遍前向。
  - `y3`（A3）：`\sys+`，再加投机解码（公开草稿模型）。这五项和 v10.35 最后锁下的那一套逐项相同。
  - `yp`（A4）：再加优化器留在卡上，六项全开。**在这个包里 `yp` 不是 `\sys+`，`\sys+` 是 `y3`。**开机格起的就是 `yp`，从六项全开起，哪一项的门没过才关哪一项，判完写进锁里；你不用选，也不改。
  - **`y1`、`y2`、`y3` 开哪几样由代码从锁里推**：锁里关掉的，它们也不开。推出来和别的臂一样的，就不重复跑，日志写 `same_switches_as_…`，这一格算“不跑”，不是失败。优化器留卡的显存门没过，就是这样：`y3` 和 `yp` 成了同一套，剩四臂照跑。
  - 任务链：P-BASE → P-STORE → P-ISO（iso、p0）→ GISO → P-BOOT（t1）→ GBOOT → P-TIME（4 块 20 格）→ P-SCORE（score）→ P-RT（RF）→ P-CLEAN；P-CLOCK 是时钟档，只交已有材料。两道门无默认放行。
  - 格序（名字前面都带 `region-8k-`）：`y-b29 y1-b29 y2-b29 y3-b29 yp-b29`、`yp-b30 y3-b30 y2-b30 y1-b30 y-b30`、`y3-b31 yp-b31 y-b31 y1-b31 y2-b31`、`y2-b32 y1-b32 y-b32 yp-b32 y3-b32`。前三块必做：第 14 小时以前轮到就开。第四块只按钟撤：开跑以前由代码算一次，放得下五格才开，放不下就整块不开，不会只开几格；这不算失败。**前面慢了，第三块（b31）开得晚，第 15 小时还没跑完**：在跑的那一格到点停下，后面的格不再起，已跑完的格当时就交回去（`RETURNED-clock.json`），本机照算两格都跑完的那几对。这不是故障：不修、不手工补跑，后面照常收尾。
  - 一格跑不成，程序当场自己再起一次；第二次还不成就空着，后面照跑。跑到底却缺必需凭据的（原因写着“必需的凭据没收下（读了三次）”）也算跑不成，照样再起一次；一臂在一块里两次都是这样，往后每块只起一次。包自己的代码读凭据时报错的不重跑，正式回传开头写着是哪几格。能带的原始文件都在回传里，其余还在云端那一格的目录里，先别清（照第六节搬去 `/mnt` 不算清）。**`y1`、`y2`、`y3` 不在开机格里起**，第一块（b29）那一格就是它们头一次真起：那里两次都没跑成的那一臂，往后每块只起一次。都由程序自己做，不用你补。
  - **`t1` 这一格最长**（上限 14,400 s，只加真在跑的时间；估约 1 h）：先比一次投机的速度（四张卡开、四张卡不开）；`y` 起一次，更新两次；32B 教师把同一批登记好的回答打三遍；`yp` 起一次，更新两次，每一项改动各有一道门。没起来就降一级再起，起来了只换没过的那几项，`yp` 最多起三次。中间有几段显卡空着在核对、在重起，不是卡死。`y1`、`y2`、`y3` 不进 `t1`。
  - **哪一项没过都不是故障**：没过的那一项关掉（投机没过就换成“不向引擎要对数概率”），计时格照跑，不用修，不再试，中途不换。省时的两道（打分收尾、优化器留卡）只记，不换级。决定写在 `$RT/results/probe-v10-38/P-BOOT/t1/` 下那一趟目录的 `y-fast-decision.json`，再抄成两份锁：`_probe/y-fast-v1035.json`、`_probe/y-fast-once-v1035.json`（文件名沿用 v10.35 的，不是拿错了包）。这三个文件谁都不改、不删。判完以后把锁里 `label`、`arms`、`outcome_codes` 三段原样记一行 `note`，也写进当次汇报。`outcome_codes` 里出现 `own_code_error`，是包自己的代码报错，当天告诉我，照样往下跑。
  - **锁里 `label` 是 `没跑`**（三次里一次对错门全过的都没有）：二十格都不跑，直接打正式回传。这是规则，不是故障：不修、不重跑，当天交给我。
  - **决定写成以前断了**（包括整个 `t1` 被杀掉）：这一趟的读数都不算，程序自己把 `t1` 从头再起一次。一次都没起来，开跑不到 4 小时也再起一趟；过了 4 小时、再不成、或 14,400 s 用完还没有决定，`GBOOT` 判 `fail`，不跑计时格，直接交回传。前面各趟的材料留着，会带回来。决定写成以后才断的，程序只补抄那两份锁，不重做。
  - **`y1`、`y2` 这两套开关是第一次在八张卡上跑，`y3` 那一套在 v10.35 里跑过**：起不来、显存不够，不改配置；照下面小修的规矩办，记下 `pool`、`teacher` 日志的行号。
  - 格表、时限、覆盖文件主窗一律不改。
  - **复用既有产物**：新栈起点 `c0`（`/data/zxyan/model/Qwen3-4B-torch_dist-es20261202-1`）与冻结批（`/data/zxyan/opd-runtime/frozen/v10.4/`）由 `P-ISO/p0` 核对哈希与路径表，缺件报错不自建。草稿模型和少算一遍前向用的私有 slime 树也在 `P-ISO` 里核（后者由包自己从装好的那一份做，装好的只读）。
- **门 `hold` 与当场小修（严格照 `probe/云端改代码指南.md`；只经 `probe/scripts/common/cloudfix.py` 这一条路）**：
  1. 门不设默认值；遇到状态码 `-1`（崩溃、卡死、启动即退、等资源超 120s、交接缺件、关口中止、题文件核对失败）时，判门任务原地每 60 秒轮询 `hold`（写 `_probe/hold-<门>.json`，不退出）。状态码 `0`（必须带证据）是有效定局，**绝不许修**。
  2. 格子、门前的步骤、计分或回传因执行故障失败、又是小毛病的，你不需等我，当场修。**每次心跳看一眼 `$RT/results/probe-v10-38/_probe/cloudfix/` 里有没有新的 `REQUEST-*.json`**（同时会有一条 orchd 报警）：调度件正停在那一格等你，**15 分钟内**没人认领就照原来的规则往下走。认领用 `cloudfix.py begin`，在它给的副本里改，填完 `FIX.md` 再 `apply`；换进去以后它自己重跑这一格。`P-RT` 正在打包时不要 `apply`，等它打完；真换了就重打一次。不打算修就马上 `decline`，省下等待。每条命令的写法和一个完整的例子在指南第 2、3 节，限额由工具自己数。orchd 自动开的修复窗也照这一套，同时只许开一条。
  3. 会改变被计时的程序、跑什么跑多少跟谁比、或者判据和算式的，一律不修：`decline` 并写清病因和你认为对的值，留给下一版。门还在 `hold` 的写 `_probe/gate-decide-<门>.json`（`{"verdict":"fail","why":"..."}`），并记 `difficult.py new`。只有 `P-BASE` 不过时才整包停下等我。
  4. **停多久**：门一停住，`_probe/hold-<门>.json` 的 `why` 是原因、`left` 是还剩几分钟；心跳里 `gate-<门>` 那一行、`orchd` 任务 `P-GATE-<门>` 的日志是同一句。修好以后照下面“外来进程铁律”里写的改名重派，剩余时间从新的一趟结束重新算。90 分钟没有新的一趟起来，门判 `fail`（`…_repair_wait_spent`），直接交正式回传。
  5. **包里的文件只经 `cloudfix.py` 改**，格表、时限、清单和名单外的文件一律不动。没登记的改动会让下一格停队；不要自行重录防改锁来代替证据。改了什么由回传自动带回，供本机逐件复核；你再记一行修过哪几条：`python3 -I -B $PKG/probe/scripts/common/probe_run.py note "一句话"`。
  6. **串行账本**：同一结果根里换代码只有登记过的小修这一条路；不手改账本、不混格、不借旧票，不能用替身补证。
- **v10.38 的计时、余时与失败说明卡（`probe/README.md` 第 2、3 节，先读）**：
  1. **外来负载由代码按格处理，你和研究者都不用操作**：`iso`、`t1` 和每个计时格起跑前采 120 s，**只记录，不等、不跳格、不重跑**，多高都照跑；每格跑着时的外载也只记录，读数进回传，判词由本机算。**本包不设全局放行：不要写 `allow-loaded` 或任何放行文件**，机器受载也照登记跑。`GISO` 若 `hold`，把 `preflight.json` 的 `blocking_findings` 原样报给我。`GISO` 停在 `giso_cards_busy` 是别人的程序还在卡上：每 10 分钟看一次 `nvidia-smi`，卡一空就照下面“外来进程铁律”里写的改名重派 `P-ISO`；`iso` 记下的 0 自己不会变，不重派就会一直等到第 15 小时。
  2. **起跑核验**：`GBOOT` 核共用环境与锁页让出的拷贝路由。开工前的格解释器信号后端自检见第二节开头，不过就停、不起格。
  3. **时间**：估计整包约 12.1 h（`t1` 约 1 h、每块五格约 2.8 h）。第 14 小时停开新块，已开的块按余时继续；第 15 小时由 P-CLOCK 交已有材料；第 16 小时硬停。每个计时格上限 7,300 s，是防卡死用的，不是计划。没跑记未跑、不回补、不填 0。
  4. **起 orchd 之前 `/data` 至少要空出 235 GB**（第二节代码块最后一行会量）：编排器空闲低于约 215 GB 时一个新任务都不派，本包自己另留 20 GB；它只写日志和小表，二十格合计几个 GB。不够，先照第二节“换包时”搬旧结果；搬完还不够就停下，把 `df` 的原样输出告诉我。
  5. **看着像错、其实是它本来的样子**：除了 `y`，各臂里会有些卡在打分、有些还在写回答；`yp` 睡下以后每张卡仍留着约 6 GB 的优化器状态，不是泄漏。五臂的学生缓存池一样大，都登记 224,000 词元。同一块里几格的秒数差得多，是这个包要量的东西，不是哪一格坏了。
  6. **`/data/zxyan/opd-runtime/frozen/v10.4`（2.8 GB）要在 `/data` 上**，缺了 `P-ISO/p0` 不过，整包停在 `GISO`：从 `/mnt/icd-sys/zxyan/` 下原样拉回，再照下面“外来进程铁律”里写的改名重派。草稿模型缺件或内容不对也停在这里，补好以后一样做。
  7. **失败说明卡与代理说明入口**：每个状态不是 `1` 的格、没放行的门、被跳过的任务，代码当场写失败说明卡。**打 `RF` 之前**用 `failure_cards.py list / show / note` 给每张卡补写具体原因与依据（拿不准就写“没能核实”，不要猜）。主窗如需另写排查笔记，只许用 `python3 -I -B $PKG/probe/scripts/common/probe_return.py agent-note add <文件> --title "<标题>"`（合计上限 6 万字，自动脱敏并入 `agent-notes.md`）；补充数据目录只许用 `probe_return.py supp --in <目录> --tag <标签>`，**严禁手工打包 docx/tar**。
- **外来进程铁律（绝不自己杀进程）**：
  - **主窗与任何子窗绝不执行 `kill`、`pkill` 或全局 `ray stop` 关非本包进程**。
  - `P-ISO/iso` 只自己核外来 GPU 进程、NUMA 与交换区，再按上面第 1 条等负载；它**不再停表等人**。`iso` 记 0 时 `GISO` 会 `hold`：把 `preflight.json` 的 `blocking_findings` 和等待记录 `_probe/v1014-wait-iso-*.json` 原样报给我。`P-ISO/p0` 报 `NEED-ENV.md` 时同样原样报给我。**占用清掉、缺件补齐以后你自己接着跑，不用等我**：先把 `$RT/results/probe-v10-38/P-ISO/iso/r1.final.json` 改名为 `r1.final.old.json`（没过的是 `p0` 就改 `P-ISO/p0/` 下同名的那一件；两格都没过就两件都改名），再 `python3 -I $S/orchd.py retry --td $TD P-ISO`；不改名直接 `retry`，程序会当它做完了跳过，`GISO` 就一直停着。`GISO` 每分钟自己重判，不用动它。
- **独占核与 16 小时绝对墙钟时限（等人不停表）**：
  - GPU 任务均已配好 `cpu_bind: gpu-numa, cpu_exclusive: true, cpu_count: 176`，不要改动。
  - 按 `probe/README.md` 的回传流程操作，任务与回传触发点见 `probe/probe.yaml`。

- **判了 `fail`、正式回传也交了，毛病后来修好了：从头再起一趟。** 同一个结果目录不能再用：正式回传交过以后，编排器不再恢复任务。

  1. 等 `P-RT`、`P-CLEAN` 都到终态，`nvidia-smi` 上一个进程都没有（别的包正在跑，就等它交完、清完再往下做：第 2 步会给 `/dev/shm` 里它的直传文件改名），再关掉守护窗：`tmux kill-window -t paper-v10-38:orchd`。
  2. 三个目录改名，什么都不删：
     ```bash
     R=$RT/results/probe-v10-38
     eval "$(python3 -I -B $PKG/probe/scripts/common/cloud_paths.py env | grep '^export PROBE_RET_DIR=')"     # 从路径表重取：窗口里可能还留着别的包的
     n=1; while [ -e "$R.r$n" ] || [ -e "$PROBE_RET_DIR.r$n" ] || [ -e "$TD.r$n" ]; do n=$((n+1)); done; echo "旧的叫 .r$n"     # .r1 已经在就用 .r2，不许覆盖
     mv "$R" "$R.r$n"; mv "$PROBE_RET_DIR" "$PROBE_RET_DIR.r$n"; mv "$TD" "$TD.r$n"
     [ ! -f "$R.r$n/_probe/start.json" ] || find /dev/shm -maxdepth 1 -type d -user "$(id -u)" -name 'opd-f64-*' -newer "$R.r$n/_probe/start.json" -exec sh -c 'mv -T "$2" "/dev/shm/old$1-${2##*/}"' _ ".r$n" {} \;     # 这一趟开钟以后留在共享内存里的直传文件，名字按路径算：不一起改名，新一趟同名的格起不来；更早的不碰
     # 用 cloudfix.py 改过包里文件的，把改动的账带上；没改过的，这一行什么也不做
     [ ! -d "$R.r$n/_probe/cloudfix" ] || { mkdir -p "$R/_probe" && cp -a "$R.r$n/_probe/cloudfix" "$R/_probe/"; }
     ```
  3. 从本节开头的 `orchd.py init` 做起；第二节的解压、进场不重做。钟从头算，还是 16 小时。
  4. 前面的回传（`….r1`）留着，两次都交；第二次开头记一行：上一次停在哪道门、为什么、修了什么。

## 四、存放与清理（`P-CLEAN` 排在正式回传之后，受最终锁保护）

- `P-STORE`（`P-ISO` 之前）按 `probe/storage-plan.json` 把需要的模型与训练数据归位到 `/data/zxyan/model/`、`/data/zxyan/DATA/`，旧回传与 `orch-*` 归位；`model/` 里点名旧模型核对指纹相符才移入待删区（`P-CLEAN` 前随时可用 `python3 -I -B $PKG/probe/scripts/cloud/layout.py restore --apply` 挪回）。
- `P-CLEAN` 排在 **`P-RT`（正式回传 `RF`）之后**，由最终锁把关：只有正式归档已完成、任务全部到终态、无 `_probe/hold-*.json`、无在修（`_probe/selfheal-active.json`）且无本包残留进程时才真删，否则只写计划退 `0`。**本包不存检查点、不晋升学生；v10.11 的两个终点目录、v10.13 的 `P-LONG-A`、`P-LONG-L` 整个结果目录（`$RT/results/probe-v10-13/` 下，含存盘、`steps-norm.jsonl`、`train-args.txt`）及其它旧结果根任何情况下都不许手工删、不许手工挪**；删留表不符时报告，不手工补删。清理运行期间不要同时执行回传或补充回传命令。你和子窗严禁手动删挪 `/data/zxyan` 下的任何东西；唯一的例外是研究者 12-22 要求的存储小工具（第六节），它自己核对、自己记账，旧结果根也只由它搬。

## 五、正式回传、心跳与问题记录

- **正式回传**：全部写到 `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.38/`。**本包不设分段回传**：正式回传 `RF` 由 `P-RT` 打出（至多 7 卷，各卷合计不超过 100 万字；原文另限 800 万字，原文过 100 万字先由程序去掉可重算明细，受保护件一件不去），`P-CLOCK` 在第 15 小时（54,000 s）强制归卷当时已有材料（打卷时正好有一格跑完就会打不成，它隔 60 秒自己再试，至多三次，不用管），不作正式验收；七检、读回后才记正式完成。清理之后另有一小份 `PURGE`（不超过 3 万字），也要交给我。若打包时报“超限”，代码会先把各卷原样存进 `retained-RF`（或 `retained-PURGE`）并指出最大的文件：把这条输出原样报给我，不要自己删字段重打。`RF`、`PURGE` 以及任何 `Rfix` 打出时，把文件名和字数告诉我。回传按 `probe/RETURN-REQUIREMENTS.md` 与 `probe/probe.yaml` 的触发点执行；不另开回传窗或验收窗。
- **回传要求写在包里**：回传清单是一张机器可读的表（必须交什么、来自哪里、怎样检查，`probe/RETURN-REQUIREMENTS.md`）。收尾时代码逐项自检，缺件在失败总览和 `MISSING.tsv` 里点名（每次都有三行全局缺件 transfer/entry、transfer/exit、operations/operator，不是故障，不用查），照常回传，不要为补缺件改代码（回传程序自己崩了除外：那是小毛病，照第三节修，再把 `apply` 印出的命令敲一遍）。
- **`P-RT` 失败怎么办**：`P-RT` 一失败，`orchd` 当场报警、自动开修复窗，不用等第 15 小时。先看它的退出码和 `md/`：

  - **退出码 3，`md/` 里有名字带 `incomplete` 的卷（`probe-return-v10.38-clock-…-incomplete-V01.md`；材料多的时候还有 `V02`、`V03`……，批号相同的是一份）**：诊断回传已经打好，不是故障。不修、不重跑；同一批号的几卷当天全交给我，再 `python3 -I $S/orchd.py accept P-RT --reason "诊断回传已交" --td $TD`。
  - **退出码 1，`md/` 里没有卷**：回传程序自己崩了。看 `P-RT` 日志最后一段，照第三节用 `cloudfix.py` 修一次。20 分钟修不好就不修了，跑 `python3 -I -B $PKG/probe/scripts/common/probe_return.py build --forced`：它绕开收尾时的判分重算，把手上的材料打成完整的卷（留 `RETURNED-clock.json`），当天交给我，说一句“这份是 forced”。
- **5 分钟心跳与看板**：心跳每 5 分钟写 `$RT/results/probe-v10-38/_probe/heartbeat.json`（含门等待与计时进度的 `cell-<任务>-<格>` 已起状态；查当前在等什么，看这个文件、`_probe/hold-*.json` 和 `_probe/v1014-wait-*.json`）。看板 `python3 -I $PKG/scripts/dash.py collect --td $TD &` 与 `python3 -I $PKG/scripts/dash.py serve --port 30390 &`，起不来记一行 `note` 即可。
- **问题记录（六要素必带）**：遇到的每一个问题当场用 `python3 -I -B $PKG/probe/scripts/common/probe_run.py note --who <窗名> "位置=... | 现象=... | 首错原行=... | 处置=... | 结果=... | 建议=..."` 记一行；若 `notes.md` 超 30 行，`P-RT` 前浓缩重记在末尾。

## 六、出场（正式回传生成并核验、`P-CLEAN` 也做完之后；用时不计入任何实验计时）

- 前提：第二节第 0 步的首次上云检查（`probe/stage/FIRST-TRIP.md`）已通过；**没通过就不做出场**，结果留在 `/data/` 下原处，并在回传说明里写一句“首次上云检查未通过，结果未迁到对象存储，留在本地”。本账号还有别的实验在写 `/data/` 时也先不做。
- 只跑下面三条：`plan-out`、`out`（都带本轮结果目录的 `--only`；本包不晋升学生，没有模型目录要迁；草稿模型的正本已经在 `/mnt`），最后 `clean-inputs` 只预览（本版工具不执行删除，`--yes` 会被拒绝；要腾空间把预览清单报给我）。**主窗不跑 `clean-outputs`**——它只由研究者在确认上传队列已空、过了最短等待之后手动跑（`probe/stage/README.md`）。
- `out` 退出码 3（本轮范围迁完但有未决件）：把未决清单写进回传说明，不重试；其他非 0：停，原样报给我。`out` 的回读只说明当时读得到，不证明对象已持久化，所以 `/data` 上那一份不当场删。
- **搬走本包的结果**（研究者 2026-12-22 定）：补充卷也打完、`out` 通过之后，看 `/data/zxyan/paper/opd/tools/store/README.md` 在不在。在：照它“跑完一个包以后”那一节做，只给本包的结果目录；它要求离 `out` 至少 30 分钟，搬之前两边重新逐件核对，有一件对不上就一件不删。下一个包已经等着开工就不等，由下一个主窗换包时搬。不在：结果留在原处，在回传说明里写一句“存储工具还没装，结果已拷到对象存储，`/data` 上那一份没删”。

```bash
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.38-20261228   # 与第 0 步同一个回执目录（U 见第二节）
REL=$(python3 -I -B -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); a=d["account_root"].rstrip("/"); print(d["dirs"]["results"][len(a)+1:])' $PKG/probe/paths.json)   # 本轮结果目录（相对账号根）
python3 -I -B $PKG/probe/stage/stage.py plan-out     --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py out          --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py clean-inputs --receipt-dir "$STAGE_RECEIPTS"   # 只预览
```
