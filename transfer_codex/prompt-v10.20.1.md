# 主窗开工语（探针包 v10.20.1；整段发给主窗）

> 用法：整段发给主窗。研究者只管第一节开头那张表里的路径；云端路径以 `probe/paths.json` 为准，不自行改写。第二至六节不在这里重复：照云端已装的 skill 通用骨架 `/data/zxyan/paper/skill/v10.20.1-20261227/multiagent.md`（开工第一步挪过去后的位置；旧位置 `/data/zxyan/multiagent.md` 留有符号链接）的第二至六节做。
>
> 这是本包唯一的主窗 Prompt。包里的 `skill/P-主窗调用.md`、`skill/P0-怎么开始.md` 只指向这一页（基座那两份写的是基座那一包，照发会去跑基座）。

请使用 multi-agent-orchestrator skill 执行以下任务。

- skill 路径：`/data/zxyan/.claude/skills/multi-agent-orchestrator/SKILL.md`（Claude Code 只在 `~/.claude/skills` 下找 skill，所以它留在原处；开工第一步把它的逐文件哈希存进 `/data/zxyan/paper/skill/v10.20.1-20261227/`）。**不升级、不降级**：版本必须正好是 `probe/base.json` 的 `skill_version`（`2.5.1`）。
- 优先级照 skill 的 R02：安全硬约束 > 包内 `probe/README.md`、`probe/云端改代码指南.md` 与 `state/manifest.json` > 本开工语 > skill 的其他默认做法。认为某条规则明显不合理时先照做，在汇报第一行写「需要你决定：……（已照规则继续）」。
- 路径前缀：`S=/data/zxyan/.claude/skills/multi-agent-orchestrator/scripts`。

> **排队次序（总控窗 2026-12-26 23:56 重排；和下面“开工以前”第 2 条不一样的地方，以这一段为准）**
>
> 研究者一次贴了几个包，让它们一个接一个跑：`v10.33-20261223`（在跑） → `v10.20.1-20261227`（**你**） → `v10.37-20270104` → `v10.42-20261227`。`v10.38-20261228`、`v10.36-20261229`、`v10.32-20261228` 这次不跑；`v10.38` 要是已经开跑了，就等它交回。
> **八张卡空着不等于轮到你**：前一个包可能也在等，或者正在解压、装教师。轮没轮到，由下面第二段只读的等待来定：把它原样放到后台跑（可能要等十几到三十几个小时，别在对话里一轮一轮地等）。它每 10 分钟看一次，自己连看几次才下结论，退出时打印一行字。**只看那一行字，不看退出码：**
>
> 0. **贴进来先看一眼缺不缺东西**：跑下面第一段，只读，几秒钟。打印“都在”就不用管；有“缺：”开头的行，把整段输出原样告诉研究者一次，然后照样开始等，轮到你以前补上就行。看完再把第二段放到后台去等。
> 1. **“可以开工”**：照“开工以前”第 2 条的 ①② 再看一眼，都对就往下做，第一次汇报里抄上这一行。② 里前一个包还在收尾，就再等，至多 1 小时。这一行说某个包“停在半路”或“没人开”的，不用再等它的 ②③。
> 2. **“还没到”**：原样再起一次。这一行说前一个包“停着不动”的，先把这一行告诉研究者一次，再起。
> 3. 等的时候不解压、不装环境、不搬结果、不起别的程序，也不碰别的包的目录、窗口和进程。
> 4. 对话被压缩过、记不清前面是谁：回来重读这一段；找不到这一段了就不开工，报告研究者。

```bash
bash -s <<'EOF'
R=/data/zxyan; ok=1   # 第一段：只看，不动任何东西
see() { local w=$1 p s; shift; for p in "$@"; do s=${p##*@}; [ "$s" = "$p" ] && s=; p=$R/${p%@*}; [ -e "$p" ] && { [ -z "$s" ] || [ "$(stat -Lc %s "$p")" = "$s" ]; } && return; done; ok=0; echo "缺：$w"; }
see '这个包的 zip（没传，或者没传完）' paper/opd/raw-zip/v10.20.1-20261227.zip@7022181
see '底环境' paper/envs/envs/es-20261202-1/slime/bin/python
see '底环境里的判分那一份' paper/envs/envs/es-20261202-1/eval/bin/python
see '冻结批' opd-runtime/frozen/v10.4
see '学生的起点' model/Qwen3-4B-torch_dist-es20261202-1
echo "看完了：$([ $ok = 1 ] && echo 都在 || echo 有缺的)；/data 还空 $(df -BG --output=avail /data 2>/dev/null | tail -n 1 | tr -d ' ')"
EOF
```

```bash
bash -s <<'EOF'
B=/data/zxyan/paper/opd; ME=v10.20.1-20261227; AHEAD="v10.33-20261223"; BEHIND="v10.37-20270104 v10.42-20261227 v10.24-20261223 v10.38-20261228"
D=$B/Transfer2byd-unpacked/Transfer2byd
back() {   # 交回了：打印时刻。到点强制交回（RETURNED-clock.json）的，满 1 小时才算
  local r f t; r=$B/Transfer2me/Transfer2me-V$(echo "$1" | sed 's/^v//; s/-.*//')
  for f in "$r/RETURNED.json" "$r/md/RETURNED.json"; do t=$(stat -c %Y "$f" 2>/dev/null) && { echo "$t"; return; }; done
  for f in "$r/RETURNED-clock.json" "$r/md/RETURNED-clock.json"; do t=$(stat -c %Y "$f" 2>/dev/null) && [ $(($(date +%s) - t)) -ge 3600 ] && { echo "$t"; return; }; done
}
t0=$(date +%s); e0=0; ok=0
while :; do
  n=$(date +%s); busy=; last=0; none=; k=0
  for x in $AHEAD $BEHIND; do t=$(back $x)
    if [ -n "$t" ]; then [ "$t" -gt $last ] && last=$t; elif [ -e "$D-$x-unpacked" ]; then busy=$x; fi; done
  for x in $AHEAD; do [ -z "$(back $x)" ] && [ ! -e "$D-$x-unpacked" ] && { none="$none $x"; k=$((k + 1)); }; done
  for d in "$D"-*-unpacked; do x=${d#$D-}; x=${x%-unpacked}   # 队里没写、后来插进来、还在跑的包
    case " $AHEAD $BEHIND $ME " in *" $x "*) continue;; esac
    [ -e "$D-v10.33-20261223-unpacked" ] && [ "$d" -nt "$D-v10.33-20261223-unpacked" ] && [ -z "$(back $x)" ] && pgrep -f "[o]rchd.py daemon.*$x" >/dev/null && busy=$x; done
  m=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null)
  idle=0; [ "$(echo "$m" | grep -c '^ *[0-9]')" = 8 ] && [ "$(echo "$m" | awk '$1 >= 2048' | wc -l)" = 0 ] && idle=1
  if [ -n "$busy" ]; then ok=0
    if [ $idle = 1 ]; then [ $e0 = 0 ] && e0=$n
      if [ $((n - e0)) -ge 10800 ]; then age=$((n - $(stat -c %Y "$D-$busy-unpacked" 2>/dev/null || echo $n)))
        # 它的调度程序还活着就不抢：它到点会自己强制交回；开包满 24 小时还没交回，才不再等
        if pgrep -f "[o]rchd.py daemon.*$busy" >/dev/null && [ $age -lt 86400 ]; then echo "还没到：$busy 停着不动，八张卡空满 3 小时，它的调度程序还活着"
        else echo "可以开工：$busy 停在半路，八张卡空满 3 小时，没有交回"; fi; break; fi
    else e0=0; fi
  else e0=0; [ $last = 0 ] && last=$t0
    w=$(pgrep -f "[p]robe_return.py|[s]tage.py out|tools/[s]tore" | wc -l)   # 前一个包还在打包、搬结果：至多等它 1 小时
    if [ $idle = 1 ] && [ $((n - last)) -ge $((k * 14400)) ] && { [ $w = 0 ] || [ $((n - last)) -ge 3600 ]; }; then ok=$((ok + 1)); else ok=0; fi
    [ $ok -ge $((k + 2)) ] && { echo "可以开工：前面的都交回了${none:+；没人开的不等了：$none}"; break; }
  fi
  [ $ok = 0 ] && [ $e0 = 0 ] && [ $((n - t0)) -ge 36000 ] && { echo "还没到：${busy:-前面的包} 还没交回${none:+，还没开的：$none}"; break; }
  sleep 600
done; date
EOF
```

## 开工以前：先做这一节，再看“零”

研究者只把这份文字发给你一次，中间不会再补发别的，夜里也不在旁边。本文写明要停下等研究者的，照停；没写的自己定、接着做，别停下来问。

1. **认版本。**这份开工语只配 `v10.20.1-20261227.zip`，定稿 2026-12-26 06:31（研究者本机时间），`probe/probe.yaml` 的 sha256 前 12 位是 `5ae455b39346`。第二节解压以后代码块里会核一次；对不上，就是传上来的 zip 和这份文字不是同一次打的：停下，告诉研究者，不拿别的 zip 代替。
2. **等别的包跑完。**前面多半是 v10.33，也可能是别的，办法一样。没有别的包在跑，直接做第 3 条。有，就等：每 10 分钟用 `sleep` 等一次，只用只读命令看下面三条；不解压、不装环境、不搬结果、不起任何程序，也不碰那个包的目录、窗口和进程。
   - ① 八张卡都空：`nvidia-smi` 里没有计算进程，每张卡已用显存不到 2 GiB。
   - ② 那个包的任务都收尾了：`python3 -I $S/orchd.py status --td <它的任务目录>`，“== 任务：”那一行里没有 running、reserved。任务目录在 `/data/zxyan/paper/opd/Transfer2byd-unpacked/` 下面，形如 `Transfer2byd-<包名>-unpacked/orch-<包名>`。守护进程（`orchd.py daemon`）、看板和窗口跑完也不会自己退，不算没跑完。
   - ③ 它的正式回传写完了：`/data/zxyan/paper/opd/Transfer2me/Transfer2me-V<版本号>/` 或它的 `md/` 里有 `RETURNED.json`（只有 `RETURNED-clock.json` 不算）。
   - 三条连着两次（隔 10 分钟）都满足就往下做。① 加上 ②、③ 里的任意一条已经满足满 1 小时，也不再等，照样往下做，第一次汇报里写清缺的是哪条、当时看到什么。只有 ① 满足、②③ 都缺，多半是那个包停在一道门上等人：把看到的原样告诉研究者一次，接着等；① 连着满 3 小时、②③ 还是都缺，就不再等，照样往下做，第一次汇报里写清。那个包留下的东西一件都不动。
3. **第一次汇报的第一行**写：包 `v10.20.1-20261227`，zip 的 sha256 前 8 位（第二节会算），指纹对上没有。研究者拿它和 `NEXT.md` 的表对一眼，就知道是不是最新版。

## 零、写死的云端路径（全部在 `probe/paths.json`，代码只读这张表）

| 用途 | 路径 |
|---|---|
| 实验包 zip | `/data/zxyan/paper/opd/raw-zip/v10.20.1-20261227.zip` |
| 解压目录（`U`） | `/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.20.1-20261227-unpacked/` |
| 包（`PKG`，zip 的根目录 `Transfer2byd/`） | `$U/Transfer2byd` |
| 任务目录（`TD`，放在解压目录里） | `$U/orch-v10.20.1-20261227` |
| 模型 / 数据 / 评测集 | `/data/zxyan/model/`、`/data/zxyan/DATA/`、`/data/zxyan/Benchmark/` |
| 环境根（`OPD_ENVS`）；本包用的环境 | `/data/zxyan/paper/envs`；`/data/zxyan/paper/envs/envs/es-20261202-1/{cuda-12.9,cuda-13.0,eval,slime,verl}` |
| 产物根（`RT`）；本包结果 | `/data/zxyan/opd-runtime`；`/data/zxyan/opd-runtime/results/probe-v10-20-1/` |
| 正式回传 | `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.20.1/`（`md/` 是要复制给研究者的分卷，`raw/` 是同一份内容的原始文件） |
| skill 要存的内容 | `/data/zxyan/paper/skill/v10.20.1-20261227/` |
| 中间产物（用完即删） | `/data/zxyan/paper/tmp/v10.20.1-20261227/`（`TMP-LOG.json` 记每项的建立与删除时间） |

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
4. **第一次汇报**写一行底环境：“已有”“装好”或“没成：首个报错”。

## 二、开工第一步：解压、核路径、整理 skill（起 orchd 之前，主窗里做）

> **信号后端自检（先读）**：本包的底子是已封的重出包 `v10.14.1-20261217`（pidfd 信号后端修复）。开工前自检：从已核路径表的 `python.cell` 取得格解释器绝对路径记为 `PYCELL`，在包根跑 `"$PYCELL" -I -B probe/tests/test_v14_pidfd_reissue.py --case supervisor`，应打印 `PASS v14 pidfd reissue supervisor` 并退出 `0`；不是就停下回报，不起格。
> **新结果根**：本包用新的 `probe-v10-20-1` 与空的本次回传命名空间。**它是 v10.20 的重出**：v10.20 的 zip、解压目录、任务目录、结果根 `probe-v10-20` 和回传 `Transfer2me-V10.20/` 都是另一个包的，不用、不续跑、不改名、不删；名字只差一个 `.1`，敲命令前看清。本包不读任何旧结果根；它们可能已经搬去对象存储，不在 `/data` 上是正常的。任何旧结果根都不得手工删除或移动。

```bash
Z=/data/zxyan/paper/opd/raw-zip/v10.20.1-20261227.zip
U=/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.20.1-20261227-unpacked
sha256sum "$Z"; mkdir -p "$U" && python3 -m zipfile -e "$Z" "$U/"
PKG=$U/Transfer2byd
sha256sum "$PKG/probe/probe.yaml" | cut -c1-12      # 应为 5ae455b39346（这份开工语只配它）；不是就停下，告诉研究者
# 清掉旧包留下的覆盖变量（代码只读路径表；设了且与表不同，p0 会判不过）
unset STUDENT_HF V104_STUDENT_HF V104_TEACHER_HF TEACHER_HF_QWEN3_32B STUDENT_REF_LOAD V104_CKPT_OUT PROMPT_DATA \
      V104_PROMPT_DATA V104_FROZEN_DIR V10_EVAL_DIR PROBE_PATHS_FILE PROBE_PATHS_OFF V105_SMALL_SMOKE V104_SMALL_SMOKE \
      V109_EVAL_SMOKE_MAX_NEW OPD_CLOUD_USER_ROOT PROBE_ROOT PROBE_RET_DIR PROBE_TMP \
      OPD_POOL_COPY PROBE_FAKE PROBE_SYNTHETIC OPD_SYNTHETIC
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare            # 先只看计划：status 应为 ok、problems 为空；然后先做本代码块下面“换包时”那一条，再往下进场
# 第 0 步 进场（用时不计入任何实验计时；说明见 $PKG/probe/stage/README.md）：只把本包路径表点到的模型、数据、题集从 /mnt/icd-sys/ 下本账号目录拷回 /data/ 下原路径，核对通过才往下走
# 首次上云先照 $PKG/probe/stage/FIRST-TRIP.md 做一次性检查（只用专用试验名，不动正式输出），记下通过与否：没通过就不做第六节的出场
# 告警（unknown-key、absent-*、external-link-skipped）把摘要记一笔后继续；必需输入缺失、空间不足、慢速、疑似读到缓存、冲突才停，原样报给我；报结果根已有文件也停下报告，不自己加 --ack-existing-results
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.20.1-20261227; mkdir -p "$STAGE_RECEIPTS"   # 回执目录：在包解压目录旁、四个数据根之外；进场、出场同用这一个
python3 -I -B $PKG/probe/stage/stage.py plan-in     --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py probe-speed --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py in          --receipt-dir "$STAGE_RECEIPTS"   # 通过后（下两行 source 之后）用 probe_run.py note "stage-in …" 只记件数、字节、实测吞吐
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare --apply    # 建目录；~/skill、~/multiagent.md 挪进 paper/skill/v10.20.1-20261227/（旧位置留符号链接）
source /data/zxyan/paper/tmp/v10.20.1-20261227/paths.env               # export OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP
export ORCH_BIN=$S/orchd.py
# tmux 的全局环境里还留着上一个包的路径，新开的会话会带进去，p0 就判不过（v10.19.1 真出过）：起 orchd 之前换成本包的
for v in OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP; do eval "tmux set-environment -g $v \"\$$v\""; done; tmux set-environment -gu PROBE_ROOT
tmux show-environment -g | grep -E '^(PROBE_RET_DIR|PROBE_ROOT|PKG|TD)='     # 应只有三行，都指着本包；不是就停下看
df -B1 --output=avail /data | tail -1      # 起 orchd 之前量：至少 230000000000（230 GB：编排器在空闲低于约 215 GB 时不派任务，本包自己约 2 GB）；不够就先照下面“换包时”搬旧结果，还不够就停下告诉我
```

- **换包时：把跑完的旧结果搬走**（研究者 2026-12-22 定：结果不在 `/data` 长留，正本放 `/mnt`，要用时再拉回来）。`/data/zxyan/paper/opd/tools/store/README.md` 在，就照它“换包时”那一节做，没有别的包在跑才做，放在后台、至多 40 分钟。它不在、但 `/data/zxyan/paper/opd/raw-zip/store-tool-20261222.zip` 在：先核 sha256 是 `8b07efd1bc874efdd77dd1908fb81a0659105add68def7bac13f27e62dd9b26c`，对上就 `python3 -m zipfile -e <这个 zip> /data/zxyan/paper/opd/tools/`，照它“第一次用”那一节跑完自检再做；对不上或自检没过就跳过，在第一次汇报里说。两样都不在就跳过。做之前先看 `/data/zxyan/paper/opd/Transfer2me/` 下跑完的旧包：`md/` 里正式回传和补充卷都在、结果目录还在 `/data` 的，就在它的 `MOVE.txt` 末尾加一行那个结果目录名（写法如 `probe-v10-17`）；v10.20 的 `probe-v10-20` 这次不加，留在原处；补充卷还没打的先不加，在第一次汇报里说一句。出错不耽误本包：记下最后 30 行，照常进场。除这个工具以外，不用任何别的办法删 `/data` 上的东西。
- `prepare` 报 `blocked` 时把输出原样报给我，不自己改路径。解压后先完整读一遍 `VERSION`（`v10.20.1 2026-12-27`）、`probe/README.md` 与 `probe/云端改代码指南.md`，不一致时先告诉我。`probe/README.md` 第 2 节列的任务链若与 `probe/probe.yaml` 不符，停下报告，不按旧表启动。`云端改代码指南.md` 是这一版新写的：小毛病你可以当场修，旧包那套自修复的办法本包不用。
- **tmux 会话**（`SES`）：`paper-v10-20-1`。

## 三、起 orchd、任务顺序、自修复与 24 小时墙钟时限

- 照骨架第二节跑 `orchd.py init --td $TD --manifest $PKG/state/manifest.json --pkg $PKG --runtime $RT …`，`init` 后立刻登记 `mainguard`：
  ```bash
  NONCE=MG-$(date +%s)-$RANDOM; echo "主窗登记暗号 $NONCE"
  python3 -I $S/mainguard.py register --td $TD --nonce $NONCE --prompt $PKG/probe/主窗开工语.md
  python3 -I $S/mainguard.py status --td $TD
  ```
- **本包只计时，不判质量**：两种布局都是我们自己的代码，生成、打分、训练轮流用满八卡，只有教师怎么进显存不同。`W`（整教师换入）：教师四份、每份两卡，常驻内存，生成完整份换进显存打分，打完换出；`Y`（锁页让出）：教师按层从锁页内存流进显存打分，学生权重不退。同块三对，每次更新 30 题 × 8 答 = 240 条，回答上限 8192、思考模式、温度 1；每格 2 次预热、8 次计分。细则在 `probe/README.md` 第 1、2 节。
  - 任务链：P-BASE / P-STORE → P-ISO（iso、p0）→ GISO → P-BOOT（t1）→ GBOOT → P-TIME（六格）→ P-SCORE（score）→ P-RT（RF）→ P-CLEAN；P-CLOCK 是时钟档，只交已有材料。两道门无默认放行。
  - 六格依次：`w-b1 y-w-b1 y-w-b2 w-b2 w-b3 y-w-b3`，都是必做，没有可砍的。一格执行失败，当场自己再起一次；第二次还失败就记失败，下一格照跑，不停包。`u15-3-diagnostic` 这个名额本包不起，回传里写着没起的原因，不是漏跑。
  - **`t1` 由两臂一起定**：`Y` 跑 1 次更新，`W` 跑 2 次。`W` 起不来会写求助单，等修或等满时限以后 `t1` 再起一次，修没修都起；所以求助单要当场看。
  - **`W` 两次都没起来，六个计时格一个不起**：`GBOOT` 判 `fail`，原因码 `gboot_whole_swap_lost`，带着第一条报错；六格各记“没跑”，程序自己直接打正式回传。这是定好的规矩（没有 `W` 就没有对子，单跑 `Y` 没有用），不是漏跑：不手工起格，不改门，不把 `W` 的份额调回去，当天把回传交给我。还剩一次没用时，门会等，写着“等 t1 再起一次”。
  - **`W` 的教师份额是 0.60，不是 0.85**：v10.20 用 0.85，头一次打分就超出显存。照那一次量到的数算，0.60 打分时每张卡最少还空着约 17 GiB。看着“没用满”是有意留的，不改。
  - **`W` 最吃内存**（估计合计约 893 GiB，另留 32 GiB；v10.20 那一次量到有 1,557 GiB）：每个 `W` 格起跑前代码自己量，不够就写明缺多少、不硬起。遇到这一条，查清是谁占着内存或 `/dev/shm`，原样报给我；不杀别人的进程，不删别人的文件。
  - 格表、时限、覆盖文件主窗一律不改。
  - **复用既有产物**：新栈起点 `c0`（`/data/zxyan/model/Qwen3-4B-torch_dist-es20261202-1`）与冻结批（`/data/zxyan/opd-runtime/frozen/v10.4/`）由 `P-ISO/p0` 核对哈希与路径表，缺件报错不自建。
- **门 `hold` 与当场小修（严格照 `probe/云端改代码指南.md`；只经 `probe/scripts/common/cloudfix.py` 这一条路）**：
  1. 门不设默认值；遇到状态码 `-1`（崩溃、卡死、启动即退、等资源超 120s、交接缺件、关口中止、题文件核对失败）时，判门任务原地每 60 秒轮询 `hold`（写 `_probe/hold-<门>.json`，不退出）。状态码 `0`（必须带证据）是有效定局，**绝不许修**。
  2. 格子、门前的步骤、计分或回传因执行故障失败、又是小毛病的，你不需等我，当场修。**每次心跳看一眼 `$RT/results/probe-v10-20-1/_probe/cloudfix/` 里有没有新的 `REQUEST-*.json`**（同时会有一条 orchd 报警）：调度件正停在那一格等你，**15 分钟内**没人认领就照原来的规则往下走。认领用 `cloudfix.py begin`，在它给的副本里改，填完 `FIX.md` 再 `apply`；换进去以后它自己重跑这一格。`P-RT` 正在打包时不要 `apply`，等它打完；真换了就重打一次。不打算修就马上 `decline`，省下等待。每条命令的写法和一个完整的例子在指南第 2、3 节，限额由工具自己数。orchd 自动开的修复窗也照这一套，同时只许开一条。
  3. 会改变被计时的程序、跑什么跑多少跟谁比、或者判据和算式的，一律不修：`decline` 并写清病因和你认为对的值，留给下一版。门还在 `hold` 的写 `_probe/gate-decide-<门>.json`（`{"verdict":"fail","why":"..."}`），并记 `difficult.py new`。`W` 的教师份额、学生缓存、分块这一类数都算“会改变被计时的程序”，不修。只有 `P-BASE` 不过、`P-ISO` 过不去或哈希锁不一致时才整包停下等我。
  4. **包里的文件只经 `cloudfix.py` 改**，格表、时限、清单和名单外的文件一律不动。没登记的改动会让下一格停队；不要自行重录防改锁来代替证据。改了什么由回传自动带回，供本机逐件复核；你再记一行修过哪几条：`python3 -I -B $PKG/probe/scripts/common/probe_run.py note "一句话"`。
  5. **串行账本**：同一结果根里换代码只有登记过的小修这一条路；不手改账本、不混格、不借旧票，不能用替身补证。
- **v10.20.1 的计时、余时与失败说明卡（`probe/README.md` 第 2、3 节，先读）**：
  1. **外来负载由代码按格处理，你和研究者都不用操作**：每个计时格起跑前采 120 s，只在超过登记硬上限时等，单格最多多等 600 s、全包合计最多多等 900 s，等不到就照跑并标记；逐格的外载读数进回传，判词由本机算。**本包不设全局放行：不要写 `allow-loaded` 或任何放行文件**，机器受载也照登记跑。`GISO` 若 `hold`，把 `preflight.json` 的 `blocking_findings` 原样报给我。
  2. **起跑核验**：`GBOOT` 核共用环境与锁页让出的拷贝路由。开工前的格解释器信号后端自检见第二节开头，不过就停、不起格。
  3. **时间**：照 v10.20 量到的用时，`t1` 约 40 分钟，`W` 一格约 50 到 62 分钟，`Y` 一格约 36 分钟，整包约 6 到 7 h；登记的上沿是 10.2 h。另加开工与进出场。第 16 小时停开新格，第 18 小时由 P-CLOCK 交已有材料，第 24 小时硬停。每格上限 `W` 12,000 s、`Y` 5,400 s、`t1` 12,000 s，都是防卡死用的，不是计划。没跑记未跑、不回补、不填 0。
  4. **`W` 每次更新里教师整份换进换出（v10.20 量到换进约 10 秒、换出约 15 秒），那一段显卡会空着**，是登记的动作，不是卡死：不提前判它卡死，也不手动停。
  5. **`/data/zxyan/opd-runtime/frozen/v10.4`（2.8 GB）要在 `/data` 上**，缺了 `P-ISO/p0` 不过，整包停在 `GISO`：你自己从 `/mnt/icd-sys/zxyan/opd-runtime/frozen/v10.4` 原样拷回来，照报一句，再照下面“外来进程铁律”里写的改名重派，自己接着跑，不用等我。
  6. **失败说明卡与代理说明入口**：每个状态不是 `1` 的格、没放行的门、被跳过的任务，代码当场写失败说明卡。**打 `RF` 之前**用 `failure_cards.py list / show / note` 给每张卡补写具体原因与依据（拿不准就写“没能核实”，不要猜）。主窗如需另写排查笔记，只许用 `python3 -I -B $PKG/probe/scripts/common/probe_return.py agent-note add <文件> --title "<标题>"`（合计上限 6 万字，自动脱敏并入 `agent-notes.md`）；补充数据目录只许用 `probe_return.py supp --in <目录> --tag <标签>`，**严禁手工打包 docx/tar**。
- **外来进程铁律（绝不自己杀进程）**：
  - **主窗与任何子窗绝不执行 `kill`、`pkill` 或全局 `ray stop` 关非本包进程**。
  - `P-ISO/iso` 只自己核外来 GPU 进程、NUMA 与交换区，再按上面第 1 条等负载；它**不再停表等人**。`iso` 记 0 时 `GISO` 会 `hold`：把 `preflight.json` 的 `blocking_findings` 和等待记录 `_probe/v1014-wait-iso-*.json` 原样报给我。`P-ISO/p0` 报 `NEED-ENV.md` 时同样原样报给我。**占用清掉、缺件补齐以后你自己接着跑，不用等我**：先把 `$RT/results/probe-v10-20-1/P-ISO/iso/r1.final.json` 改名为 `r1.final.old.json`（没过的是 `p0` 就改 `P-ISO/p0/` 下同名的那一件），再 `python3 -I $S/orchd.py retry --td $TD P-ISO`；不改名直接 `retry`，程序会当它做完了跳过，`GISO` 就一直停着。`GISO` 每分钟自己重判，不用动它。
- **独占核与 24 小时绝对墙钟时限（等人不停表）**：
  - GPU 任务均已配好 `cpu_bind: gpu-numa, cpu_exclusive: true, cpu_count: 176`，不要改动。
  - 按 `probe/README.md` 的回传流程操作，任务与回传触发点见 `probe/probe.yaml`。

## 四、存放与清理（`P-CLEAN` 排在正式回传之后，受最终锁保护）

- `P-STORE`（`P-ISO` 之前）按 `probe/storage-plan.json` 把需要的模型与训练数据归位到 `/data/zxyan/model/`、`/data/zxyan/DATA/`，旧回传与 `orch-*` 归位；`model/` 里点名旧模型核对指纹相符才移入待删区（`P-CLEAN` 前随时可用 `python3 -I -B $PKG/probe/scripts/cloud/layout.py restore --apply` 挪回）。
- `P-CLEAN` 排在 **`P-RT`（正式回传 `RF`）之后**，由最终锁把关：只有正式归档已完成、任务全部到终态、无 `_probe/hold-*.json`、无在修（`_probe/selfheal-active.json`）且无本包残留进程时才真删，否则只写计划退 `0`。**本包不存检查点、不晋升学生；v10.11 的两个终点目录、v10.13 的 `P-LONG-A`、`P-LONG-L` 整个结果目录（`$RT/results/probe-v10-13/` 下，含存盘、`steps-norm.jsonl`、`train-args.txt`）及其它旧结果根任何情况下都不许手工删、不许手工挪**；删留表不符时报告，不手工补删。清理运行期间不要同时执行回传或补充回传命令。你和子窗严禁手动删挪 `/data/zxyan` 下的任何东西；唯一的例外是研究者 12-22 要求的存储小工具（第六节），它自己核对、自己记账，旧结果根也只由它搬。

## 五、正式回传、心跳与问题记录

- **正式回传**：全部写到 `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.20.1/`。**本包不设分段回传**：正式回传 `RF` 由 `P-RT` 打出（打包后的各卷合计不超过 1,000,000 字、至多 7 卷；原文多大不管，六格的逐秒显存采样就有两千多万字，是正常的，打包要几分钟），`P-CLOCK` 在第 18 小时（64,800 s）强制归卷当时已有材料，不作正式验收；七检、读回后才记正式完成。清理之后另有一小份 `PURGE`（不超过 3 万字），也要交给我。若打包时报“超限”，代码会先把各卷原样存进回传目录下的 `retained-RF-<一串数字>/md/`（或 `retained-PURGE-…`）并指出最大的文件：把这条输出和那个文件夹的完整路径原样报给我，不要自己删字段重打。那里面就是打好的各卷，研究者可以直接取走。`summary.md` 里写着“v10.20.1 RF 附注第 1 档”的，是七卷放不下、六份显存采样换成了摘要：回传照样有效，原件在补充卷里。`RF`、`PURGE` 以及任何 `Rfix` 打出时，把文件名和字数告诉我。回传按 `probe/RETURN-REQUIREMENTS.md` 与 `probe/probe.yaml` 的触发点执行；不另开回传窗或验收窗。
- **补充卷（必做，研究者不会另外再发这一段）**：六个格（最后一格是 `y-w-b3`，或者六格都记了“没跑”）都有终态以后跑一次，正式回传交之前、交之后都行，`P-CLEAN` 跑完了也照样跑；**还有计时格在跑时绝不能跑**（打包要占一个 CPU 核一分多钟）。把结果搬走以前必须先做它。

```bash
(
cd "$PKG" || exit 1
PKG=$(pwd)
R=$(python3 -I -B -c 'import sys; sys.path.insert(0, "probe/scripts/common"); import probe_lib as L; print(L.probe_root(L.load_spec("probe/probe.yaml")))')
S=$(mktemp -d)
(cd "$R" && find P-TIME/*w-b[123]/r1-a* -maxdepth 1 \( -name mem-sample.csv -o -name opd6-result.json -o -name tenancy-phases.jsonl -o -name sweeps.jsonl -o -name v12-load.jsonl \) -exec cp -p --parents {} "$S"/ \;)
(cd "$R" && python3 -I -B -c '
import json, sys
from pathlib import Path
for m in sorted(Path("P-TIME").glob("*/r1-a*/monitor.jsonl")):
    o = Path(sys.argv[1]) / m.with_name("load-in.tsv"); o.parent.mkdir(parents=True, exist_ok=True)
    with open(m, encoding="utf-8", errors="replace") as f, open(o, "w") as g:
        g.write("ts\tforeign_pct\tslot_busy_pct\tmax_core_foreign_pct\n")
        for line in f:
            try:
                q = json.loads(line); a = q["cpu"]["aggregate"]
                g.write("\t".join(str(v) for v in (q["ts"], a["foreign_pct"], a["slot_busy_pct"], a["max_core_foreign_pct"])) + "\n")
            except (ValueError, KeyError, TypeError):
                pass
' "$S")
n() { find "$S" -type f -name "$1" | wc -l; }
echo "原件：显存 $(n mem-sample.csv)，结果 $(n opd6-result.json)，打分分段 $(n tenancy-phases.jsonl)，逐层 $(n sweeps.jsonl)，开跑前外载 $(n v12-load.jsonl)，格内外载 $(n load-in.tsv)"
python3 -I -B "$PKG/probe/scripts/common/probe_return.py" supp --in "$S" --tag wy
)
```

  正常时倒数第二行是“原件 显存 6，结果 6，打分分段 6，逐层 3，开跑前外载 6，格内外载 6”，最后一行以“补充回传已打：”开头。数目不一样、中间报错都不要紧：不改脚本、不重跑计时格，把打印的原文写进回传说明。文件在回传目录的 `md/` 里，名字以 `supp-wy-v10.20.1-` 开头，和正式回传一起告诉研究者。
- **回传要求写在包里**：回传清单是一张机器可读的表（必须交什么、来自哪里、怎样检查，`probe/RETURN-REQUIREMENTS.md`）。收尾时代码逐项自检，缺件在失败总览和 `MISSING.tsv` 里点名（每次都有三行全局缺件 transfer/entry、transfer/exit、operations/operator，不是故障，不用查），照常回传，不要为补缺件改代码（回传程序自己崩了除外：那是小毛病，照第三节修，再把 `apply` 印出的命令敲一遍）。
- **5 分钟心跳与看板**：心跳每 5 分钟写 `$RT/results/probe-v10-20-1/_probe/heartbeat.json`（含门等待与计时进度的 `cell-<任务>-<格>` 已起状态；查当前在等什么，看这个文件、`_probe/hold-*.json` 和 `_probe/v1014-wait-*.json`）。看板 `python3 -I $PKG/scripts/dash.py collect --td $TD &` 与 `python3 -I $PKG/scripts/dash.py serve --port 30390 &`，起不来记一行 `note` 即可。
- **问题记录（六要素必带）**：遇到的每一个问题当场用 `python3 -I -B $PKG/probe/scripts/common/probe_run.py note --who <窗名> "位置=... | 现象=... | 首错原行=... | 处置=... | 结果=... | 建议=..."` 记一行；若 `notes.md` 超 30 行，`P-RT` 前浓缩重记在末尾。

- **顺手取一次曲线（总控窗 2026-12-26 14:47 加；只读，约两分钟，不用显卡、不改包）**：计时格都有终态、上面的补充卷打完以后跑一次；`P-CLEAN` 正在跑就等它跑完。它从以前几个包跑完的结果里取出每张卡的显存和利用率，论文的图要用。

```bash
(
e=/data/zxyan/paper/tmp/v10.20.1-20261227/paths.env; [ -e "$e" ] && . "$e"
: "${RT:?先 source 第二节写出的 paths.env}" "${PKG:?先 source 第二节写出的 paths.env}"
U=$(dirname $RT); M=/mnt/icd-sys/$(basename $U); N=$U/paper/tmp/v10.35-side-curves
Z=$U/paper/opd/raw-zip; D=$Z/v10.35-side
[ -e "$Z/v10.35-side-20261226.zip" ] || { echo "没有这个小工具，跳过"; exit 0; }
echo "4c93982f90c5856e8b07476b7d88828d30e234c7362b8207f503cf3928d13e22  $Z/v10.35-side-20261226.zip" | sha256sum -c && python3 -m zipfile -e $Z/v10.35-side-20261226.zip $Z/ || exit 1
python3 -I -B $D/curves_extract.py --results $RT/results --results $M/opd-runtime/results --kdf-state $U/paper/k231 --out $N && nice -n 19 python3 -I -B $PKG/probe/scripts/common/probe_return.py supp --in $N --tag curves
)
```

  印“没有这个小工具，跳过”就不用管。印 `ALL WELL` 或 `PARTLY` 都会接着打包（`PARTLY` 后面写着缺哪几格，不补跑、不去找）。印 `STOP` 或报别的错：不修、不重跑，把原文写进回传说明。满 5 分钟没动静，按一次 Ctrl-C，它会把已经读到的写出来。文件在回传目录的 `md/` 里，名字以 `supp-curves-` 开头，和正式回传一起给研究者。

## 六、出场（正式回传生成并核验、`P-CLEAN` 也做完之后；用时不计入任何实验计时）

- 前提：第二节第 0 步的首次上云检查（`probe/stage/FIRST-TRIP.md`）已通过；**没通过就不做出场**，结果留在 `/data/` 下原处，并在回传说明里写一句“首次上云检查未通过，结果未迁到对象存储，留在本地”。本账号还有别的实验在写 `/data/` 时也先不做。
- 只跑下面三条：`plan-out`、`out`（都带本轮结果目录的 `--only`；本包不晋升学生，没有模型目录要迁），最后 `clean-inputs` 只预览（本版工具不执行删除，`--yes` 会被拒绝；要腾空间把预览清单报给我）。**主窗不跑 `clean-outputs`**——它只由研究者在确认上传队列已空、过了最短等待之后手动跑（`probe/stage/README.md`）。
- `out` 退出码 3（本轮范围迁完但有未决件）：把未决清单写进回传说明，不重试；其他非 0：停，原样报给我。`out` 的回读只说明当时读得到，不证明对象已持久化，所以 `/data` 上那一份不当场删。
- **搬走本包的结果**（研究者 2026-12-22 定）：补充卷也打完、`out` 通过之后，看 `/data/zxyan/paper/opd/tools/store/README.md` 在不在。在：照它“跑完一个包以后”那一节做，只给本包的结果目录；它要求离 `out` 至少 30 分钟，搬之前两边重新逐件核对，有一件对不上就一件不删。下一个包已经等着开工就不等，由下一个主窗换包时搬。不在：结果留在原处，在回传说明里写一句“存储工具还没装，结果已拷到对象存储，`/data` 上那一份没删”。

```bash
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.20.1-20261227   # 与第 0 步同一个回执目录（U 见第二节）
REL=$(python3 -I -B -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); a=d["account_root"].rstrip("/"); print(d["dirs"]["results"][len(a)+1:])' $PKG/probe/paths.json)   # 本轮结果目录（相对账号根）
python3 -I -B $PKG/probe/stage/stage.py plan-out     --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py out          --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py clean-inputs --receipt-dir "$STAGE_RECEIPTS"   # 只预览
```
