# 主窗开工语（探针包 v10.50.1；整段发给主窗）

> 用法：整段发给主窗。研究者只管第一节开头那张表里的路径；云端路径以 `probe/paths.json` 为准，不自行改写。第二至六节不在这里重复：照云端已装的 skill 通用骨架 `/data/zxyan/paper/skill/v10.50.1-20261229/multiagent.md`（开工第一步挪过去后的位置；旧位置 `/data/zxyan/multiagent.md` 留有符号链接）的第二至六节做。
>
> 这是本包唯一的主窗 Prompt。包里的 `skill/P-主窗调用.md`、`skill/P0-怎么开始.md` 只指向这一页（基座那两份写的是基座那一包，照发会去跑基座）。

请使用 multi-agent-orchestrator skill 执行以下任务。

- skill 路径：`/data/zxyan/.claude/skills/multi-agent-orchestrator/SKILL.md`（Claude Code 只在 `~/.claude/skills` 下找 skill，所以它留在原处；开工第一步把它的逐文件哈希存进 `/data/zxyan/paper/skill/v10.50.1-20261229/`）。**不升级、不降级**：版本必须正好是 `probe/base.json` 的 `skill_version`（`2.5.1`）。
- 优先级照 skill 的 R02：安全硬约束 > 包内 `probe/README.md`、`probe/云端改代码指南.md` 与 `state/manifest.json` > 本开工语 > skill 的其他默认做法。认为某条规则明显不合理时先照做，在汇报第一行写「需要你决定：……（已照规则继续）」。
- 路径前缀：`S=/data/zxyan/.claude/skills/multi-agent-orchestrator/scripts`。

> **排队次序（总控窗 2026-12-28 22:59 重排；和下面“开工以前”第 2 条、第二节开头“上一个包收了尾，才动手”不一样的地方，以这一段为准）**
>
> 研究者一次贴了几个包，让它们一个接一个跑：`v10.33-20261223`（已交回） → `v10.20.1-20261227` → `v10.37-20270104` → `v10.42-20261227` → `v10.48-20261228` → `v10.49-20261228` → `v10.50-20261229` → `v10.24-20261223` → `v10.49.1-20261229` → `v10.50.1-20261229`（**你**） → `v10.32.2-20261230` → `v10.39-20270104` → `v10.51-20261230`。`v10.33-20261223` 和 `v10.38-20261228` 早就跑完交回了，不用等它们。
> **八张卡空着不等于轮到你**：前一个包可能也在等，或者正在解压、装教师。轮没轮到，由下面第二段等待来定（只读；轮到你的那一刻占一个位子，就是 `Transfer2byd-unpacked/.queue/` 里一个小目录，几个窗同时等到也只放一个，别删它）：把它原样放到后台跑（可能要等十几到三十几个小时，别在对话里一轮一轮地等）。它每 10 分钟看一次，自己连看几次才下结论，退出时打印一行字。**只看那一行字，不看退出码：**
>
> 0. **贴进来先看一眼缺不缺东西**：跑下面第一段，只读，几秒钟。打印“都在”就不用管；有“缺：”开头的行，把整段输出原样告诉研究者一次，然后照样开始等，轮到你以前补上就行。看完再把第二段放到后台去等。
> 1. **“可以开工”**：照“开工以前”第 2 条的 ①② 再看一眼，都对就往下做，第一次汇报里抄上这一行。② 里前一个包还在收尾，就再等，至多 1 小时。这一行说某个包“停在半路”或“没人开”的，不用再等它的 ②③；前一个包只交了诊断卷（名字带 `incomplete`）或 `RETURNED-clock.json` 的，也算交回了，第二节开头要的 `RETURNED.json` 不用等。位子给你留两个半小时，这以内把包解压出来；真拖过了，先把第二段原样再起一次。
> 2. **“还没到”**：原样再起一次。后台那一段没打印这两句就没了的（机器重启、窗口重开），也原样再起。这一行说前一个包“停着不动”的，先把这一行告诉研究者一次，再起。
> 3. 等的时候不解压、不装环境、不搬结果、不起别的程序，也不碰别的包的目录、窗口和进程。
> 4. 对话被压缩过、记不清前面是谁：回来重读这一段；找不到这一段了就不开工，报告研究者。

```bash
bash -s <<'EOF'
R=/data/zxyan; ok=1   # 第一段：只看，不动任何东西
see() { local w=$1 p s; shift; for p in "$@"; do s=${p##*@}; [ "$s" = "$p" ] && s=; p=$R/${p%@*}; [ -e "$p" ] && { [ -z "$s" ] || [ "$(stat -Lc %s "$p")" = "$s" ]; } && return; done; ok=0; echo "缺：$w"; }
see '这个包的 zip（没传，或者没传完）' paper/opd/raw-zip/v10.50.1-20261229.zip@7014861
see '底环境' paper/envs/envs/es-20261202-1/slime/bin/python
see '底环境里的判分那一份' paper/envs/envs/es-20261202-1/eval/bin/python
see '冻结批' opd-runtime/frozen/v10.4
see '学生的起点' model/Qwen3-4B-torch_dist-es20261202-1
echo "看完了：$([ $ok = 1 ] && echo 都在 || echo 有缺的)；/data 还空 $(df -BG --output=avail /data 2>/dev/null | tail -n 1 | tr -d ' ')"
EOF
```

```bash
bash -s <<'EOF'
B=/data/zxyan/paper/opd; ME=v10.50.1-20261229; AHEAD="v10.33-20261223 v10.20.1-20261227 v10.37-20270104 v10.42-20261227 v10.48-20261228 v10.49-20261228 v10.50-20261229 v10.24-20261223 v10.49.1-20261229"; BEHIND="v10.32.2-20261230 v10.39-20270104 v10.51-20261230 v10.38-20261228"
D=$B/Transfer2byd-unpacked/Transfer2byd; Q=$B/Transfer2byd-unpacked/.queue; E=v10.32.1-20261228; S=v10.25.1-20261226   # S：六小时的短包，前面留了位子的还没传上来就由它垫
back() {   # 交回了：打印时刻。到点强制交回的、开机没过只交得出诊断卷（名字带 incomplete）的，满 1 小时才算
  local r f t; r=$B/Transfer2me/Transfer2me-V$(echo "$1" | sed 's/^v//; s/-.*//')
  for f in "$r/RETURNED.json" "$r/md/RETURNED.json"; do t=$(stat -c %Y "$f" 2>/dev/null) && { echo "$t"; return; }; done
  t=$(stat -c %Y "$r/RETURNED-clock.json" "$r/md/RETURNED-clock.json" "$r"/md/*incomplete*.md 2>/dev/null | sort -n | tail -n 1)
  [ -n "$t" ] && [ $(($(date +%s) - t)) -ge 3600 ] && echo "$t"
}
env_there() { [ -f "$B/../envs/envs/es-20261217-asyncopd-native/native/.build/DONE" ] || [ "$(stat -Lc %s "$B/raw-zip/Environment-v10.18-asyncopd-20261218.zip" 2>/dev/null)" = 5410626206 ]; }   # v10.32.1 要的 AsyncOPD 环境：装好了，或者 zip 传齐了
opened() { [ -e "$D-$1-unpacked" ]; }
alive() { pgrep -f "[o]rchd.py daemon.*$1" >/dev/null; }
turn() {   # 几个窗同时等到，只放一个：占一个位子（.queue 里一个小目录），占到的才开工；占了 2 个半小时还没解压的作废
  local i=0 w a l=9000; [ $ME = $S ] && l=10200   # 占着位子没了动静的，垫场的晚 20 分钟才接，先让正主
  while [ -d "$Q/$((i + 1))" ]; do i=$((i + 1)); done
  if [ $i -gt 0 ]; then w=$(cat "$Q/$i/who" 2>/dev/null); a=$((n - $(stat -c %Y "$Q/$i")))
    [ "$w" = "$ME" ] && [ $a -lt 9000 ] && return 0
    if [ -n "$w" ] && opened "$w" && { [ -n "$(back "$w")" ] || [ "$w" = "$busy" ]; }; then :; elif [ $a -lt $l ] || { [ -n "$w" ] && alive "$w"; }; then return 1; fi; fi   # 占位的那个包：交回了，或者就是停在半路的那个，才轮到下一个
  i=$((i + 1)); mkdir -p "$Q" 2>/dev/null; mkdir "$Q/$i" 2>/dev/null && { echo "$ME" > "$Q/$i/who"; return 0; }
  [ ! -d "$Q/$i" ]   # 别人刚占到：接着等；位子根本建不了：不占，照旧开工
}
t0=$(date +%s); e0=0; ok=0; was=
while :; do
  n=$(date +%s); busy=; last=0; base=0; none=; k=0; p=0; seen=0; i=0
  for x in $AHEAD $BEHIND; do t=$(back $x); [ "${t:-0}" -gt $last ] && last=$t; done
  for x in $AHEAD; do [ $x = $S ] && continue; t=$(back $x); [ "${t:-0}" -gt $base ] && base=$t; done   # 留位子的钟从排在前面的最后一次交回算起；垫场的跑过，不重新等
  for x in $AHEAD $BEHIND; do [ -z "$(back $x)" ] && opened $x && ! alive $x && [ "$(stat -c %Y "$D-$x-unpacked")" -ge $last ] && busy=$x; done   # 停在半路、后面已经有包交回的，不再为它等
  for x in $AHEAD $BEHIND; do [ -z "$(back $x)" ] && opened $x && alive $x && busy=$x; done
  for x in $AHEAD; do i=$((i + 1)); [ $x != $S ] && { [ -n "$(back $x)" ] || opened $x; } && seen=$i; done; i=0   # 垫场的先跑过，不算“排在后面的已经开过”
  for x in $AHEAD; do i=$((i + 1)); { [ -n "$(back $x)" ] || opened $x; } && continue; none="$none $x"   # 没人开的包：一个多等 2 小时；排在它后面的已经开过了，就不再为它等
    if [ $x = $E ]; then env_there || { none="$none（它的环境包没传齐，不等）"; continue; }; elif [ $i -lt $seen ]; then continue; fi; k=$((k + 1)); case $x in v10.49-*|v10.50-*) p=$((p + 3600));; esac; done   # 给这两个留的位子多等 1 小时
  b=$k; y=$((k * 7200 + p)); [ $ME = $S ] && [ $p -gt 0 ] && [ $y -gt 9000 ] && { y=9000; k=1; }   # 给留了位子的那两个垫：至多等两个半小时，别人都比它晚；前面有包停在半路时，仍照原来的位次 b 往后排
  for d in "$D"-*-unpacked; do x=${d#$D-}; x=${x%-unpacked}   # 队里没写、后来插进来、还在跑的包
    case " $AHEAD $BEHIND $ME " in *" $x "*) continue;; esac
    [ -e "$D-v10.33-20261223-unpacked" ] && [ "$d" -nt "$D-v10.33-20261223-unpacked" ] && [ -z "$(back $x)" ] && alive $x && busy=$x; done
  m=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null)
  idle=0; [ "$(echo "$m" | grep -c '^ *[0-9]')" = 8 ] && [ "$(echo "$m" | awk '$1 >= 2048' | wc -l)" = 0 ] && idle=1
  if [ $ME = $E ] && ! env_there; then ok=0; e0=0; was=
  elif [ -n "$busy" ]; then ok=0; [ "$busy" = "$was" ] || { e0=0; was=$busy; }
    if [ $idle = 1 ]; then [ $e0 = 0 ] && e0=$n
      if [ $((n - e0)) -ge $((10800 + b * 1800)) ]; then a=$((n - $(stat -c %Y "$D-$busy-unpacked" 2>/dev/null || echo $n)))
        # 它的调度程序还活着就不抢：它到点会自己强制交回；开包满 24 小时还没交回，才不再等
        if alive $busy && [ $a -lt 86400 ]; then echo "还没到：$busy 停着不动，八张卡空满 3 小时，它的调度程序还活着"; break
        elif turn; then echo "可以开工：$busy 停在半路，八张卡空满 3 小时，没有交回"; break; fi; fi
    else e0=0; fi
  else e0=0; was=; [ $last = 0 ] && last=$t0; [ $base = 0 ] && base=$t0
    w=$(pgrep -f "[p]robe_return.py|[s]tage.py out|tools/[s]tore" | wc -l)   # 前一个包还在打包、搬结果：至多等它 1 小时
    if [ $idle = 1 ] && [ $((n - base)) -ge $y ] && { [ $w = 0 ] || [ $((n - last)) -ge 3600 ]; }; then ok=$((ok + 1)); else ok=0; fi
    if [ $ok -ge $((k + 2)) ]; then turn && { echo "可以开工：前面的都交回了${none:+；没人开的不等了：$none}"; break; }; ok=$((ok - 1)); fi   # 位子在别人手里：下一眼再试
  fi
  [ $ok = 0 ] && [ $e0 = 0 ] && [ $((n - t0)) -ge 36000 ] && { [ $ME = $E ] && ! env_there && { echo "还没到：AsyncOPD 的环境包还没传齐，先让后面的走；传齐了照这一段接着等就行"; break; }; echo "还没到：${busy:-前面的包} 还没交回${none:+，还没开的：$none}"; break; }
  sleep 600
done; date
EOF
```

## 开工以前：先做这一节，再看“零”

研究者只把这份文字发给你一次，中间不会再补发别的，夜里也不在旁边。本文写明要停下等研究者的，照停；没写的自己定、接着做，别停下来问。

1. **认版本。**这份开工语只配 `v10.50.1-20261229.zip`，定稿 2026-12-28 20:32（研究者本机时间），`probe/probe.yaml` 的 sha256 前 12 位是 `2a9d7cf13099`。第二节解压以后代码块里会核一次；对不上，就是传上来的 zip 和这份文字不是同一次打的：停下，告诉研究者，不拿别的 zip 代替。
2. **等别的包跑完。**没有别的包在跑，直接做第 3 条。有，就等：每 10 分钟用 `sleep` 等一次，只用只读命令看下面三条；不解压、不装环境、不搬结果、不起任何程序，也不碰那个包的目录、窗口和进程。
   - ① 八张卡都空：`nvidia-smi` 里没有计算进程，每张卡已用显存不到 2 GiB。
   - ② 那个包的任务都收尾了：`python3 -I $S/orchd.py status --td <它的任务目录>`，“== 任务：”那一行里没有 running、reserved。任务目录在 `/data/zxyan/paper/opd/Transfer2byd-unpacked/` 下面，形如 `Transfer2byd-<包名>-unpacked/orch-<包名>`。守护进程（`orchd.py daemon`）、看板和窗口跑完也不会自己退，不算没跑完。
   - ③ 它的正式回传写完了：`/data/zxyan/paper/opd/Transfer2me/Transfer2me-V<版本号>/` 或它的 `md/` 里有 `RETURNED.json`（只有 `RETURNED-clock.json` 不算）。
   - 三条连着两次（隔 10 分钟）都满足就往下做。① 加上 ②、③ 里的任意一条已经满足满 1 小时，也不再等，照样往下做，第一次汇报里写清缺的是哪条、当时看到什么。只有 ① 满足、②③ 都缺，多半是那个包停在一道门上等人：把看到的原样告诉研究者一次，接着等；① 连着满 3 小时、②③ 还是都缺，就不再等，照样往下做，第一次汇报里写清。那个包留下的东西一件都不动。
3. **第一次汇报的第一行**写：包 `v10.50.1-20261229`，zip 的 sha256 前 8 位（第二节会算），指纹对上没有。研究者拿它和 `NEXT.md` 的表对一眼，就知道是不是最新版。

## 零、写死的云端路径（全部在 `probe/paths.json`，代码只读这张表）

| 用途 | 路径 |
|---|---|
| 实验包 zip | `/data/zxyan/paper/opd/raw-zip/v10.50.1-20261229.zip` |
| 解压目录（`U`） | `/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.50.1-20261229-unpacked/` |
| 包（`PKG`，zip 的根目录 `Transfer2byd/`） | `$U/Transfer2byd` |
| 任务目录（`TD`，放在解压目录里） | `$U/orch-v10.50.1-20261229` |
| 模型 / 数据 / 评测集 | `/data/zxyan/model/`、`/data/zxyan/DATA/`、`/data/zxyan/Benchmark/` |
| 环境根（`OPD_ENVS`）；本包用的环境 | `/data/zxyan/paper/envs`；`/data/zxyan/paper/envs/envs/es-20261202-1/{cuda-12.9,cuda-13.0,eval,slime,verl}` |
| 产物根（`RT`）；本包结果 | `/data/zxyan/opd-runtime`；`/data/zxyan/opd-runtime/results/probe-v10-50-1/` |
| 正式回传 | `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.50.1/`（`md/` 是要复制给研究者的分卷，`raw/` 是同一份内容的原始文件） |
| skill 要存的内容 | `/data/zxyan/paper/skill/v10.50.1-20261229/` |
| 中间产物（用完即删） | `/data/zxyan/paper/tmp/v10.50.1-20261229/`（`TMP-LOG.json` 记每项的建立与删除时间） |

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
4. **没有要下载的**：这一包不用草稿模型，不要去下。模型、数据和题集都在路径表里，由第二节第 0 步拷进来。
5. **第一次汇报**一行：底环境写“已有”“装好”或“没成：首个报错”。

## 二、开工第一步：解压、核路径、整理 skill（起 orchd 之前，主窗里做）

> **信号后端自检（先读）**：本包的底子是已封的重出包 `v10.14.1-20261217`（pidfd 信号后端修复）。开工前自检：从已核路径表的 `python.cell` 取得格解释器绝对路径记为 `PYCELL`，在包根跑 `"$PYCELL" -I -B probe/tests/test_v14_pidfd_reissue.py --case supervisor`，应打印 `PASS v14 pidfd reissue supervisor` 并退出 `0`；不是就停下回报，不起格。
> **新结果根**：本包用新的 `probe-v10-50-1` 与空的本次回传命名空间。旧结果里本包只读一个小文件，只读不改：上一包 v10.49.1 的 `_probe/v1047-effective.json`（它实跑的是哪一版）。程序自己先到 `/data/zxyan/opd-runtime/results/probe-v10-49-1/` 找，没有再到 `/mnt/icd-sys/zxyan/opd-runtime/results/probe-v10-49-1/` 找；两处都没有也照跑，只是开机多约 0.8 小时，不停下来问，也不要手抄一份。别的旧结果根都不读；它们可能已经搬去对象存储，不在 `/data` 上是正常的。任何旧结果根都不得手工删除或移动。**这一包顶替 v10.50**：那一版停在开机的题序核对，一次更新也没练；它的结果根 `probe-v10-50` 和回传留着，不用动，这一包从头开跑。

```bash
Z=/data/zxyan/paper/opd/raw-zip/v10.50.1-20261229.zip
U=/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.50.1-20261229-unpacked
sha256sum "$Z"; mkdir -p "$U" && python3 -m zipfile -e "$Z" "$U/"
PKG=$U/Transfer2byd
sha256sum "$PKG/probe/probe.yaml" | cut -c1-12      # 应为 2a9d7cf13099（这份开工语只配它）；不是就停下，告诉研究者
# 清掉旧包留下的覆盖变量（代码只读路径表；设了且与表不同，p0 会判不过）
unset STUDENT_HF V104_STUDENT_HF V104_TEACHER_HF TEACHER_HF_QWEN3_32B STUDENT_REF_LOAD V104_CKPT_OUT PROMPT_DATA \
      V104_PROMPT_DATA V104_FROZEN_DIR V10_EVAL_DIR PROBE_PATHS_FILE PROBE_PATHS_OFF V105_SMALL_SMOKE V104_SMALL_SMOKE \
      V109_EVAL_SMOKE_MAX_NEW OPD_CLOUD_USER_ROOT PROBE_ROOT PROBE_RET_DIR PROBE_TMP \
      OPD_POOL_COPY PROBE_FAKE PROBE_SYNTHETIC OPD_SYNTHETIC
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare            # 先只看计划：status 应为 ok、problems 为空；然后先做本代码块下面“换包时”那一条，再往下进场
# 第 0 步 进场（用时不计入任何实验计时；说明见 $PKG/probe/stage/README.md）：只把本包路径表点到的模型、数据、题集从 /mnt/icd-sys/ 下本账号目录拷回 /data/ 下原路径，核对通过才往下走
# 首次上云先照 $PKG/probe/stage/FIRST-TRIP.md 做一次性检查（只用专用试验名，不动正式输出），记下通过与否：没通过就不做第六节的出场
# 告警（unknown-key、absent-*、external-link-skipped）把摘要记一笔后继续；必需输入缺失、空间不足、慢速、疑似读到缓存、冲突才停，原样报给我；报结果根已有文件也停下报告，不自己加 --ack-existing-results
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.50.1-20261229; mkdir -p "$STAGE_RECEIPTS"   # 回执目录：在包解压目录旁、四个数据根之外；进场、出场同用这一个
python3 -I -B $PKG/probe/stage/stage.py plan-in     --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py probe-speed --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py in          --receipt-dir "$STAGE_RECEIPTS"   # 通过后（下两行 source 之后）用 probe_run.py note "stage-in …" 只记件数、字节、实测吞吐
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare --apply    # 建目录；~/skill、~/multiagent.md 挪进 paper/skill/v10.50.1-20261229/（旧位置留符号链接）
source /data/zxyan/paper/tmp/v10.50.1-20261229/paths.env               # export OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP
export ORCH_BIN=$S/orchd.py
# tmux 的全局环境里还留着上一个包的路径，新开的会话会带进去，p0 就判不过（v10.19.1 真出过）：起 orchd 之前换成本包的
for v in OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP; do eval "tmux set-environment -g $v \"\$$v\""; done; tmux set-environment -gu PROBE_ROOT
tmux show-environment -g | grep -E '^(PROBE_RET_DIR|PROBE_ROOT|PKG|TD)='     # 应只有三行，都指着本包；不是就停下看
df -B1 --output=avail /data | tail -1      # 起 orchd 之前量：至少 347000000000（347 GB）；不够就先照下面“换包时”搬旧结果，还不够就停下告诉我
```

- **换包时：把跑完的旧结果搬走**（研究者 2026-12-22 定：结果不在 `/data` 长留，正本放 `/mnt`，要用时再拉回来）。`/data/zxyan/paper/opd/tools/store/README.md` 在，就照它“换包时”那一节做，没有别的包在跑才做，放在后台、至多 40 分钟。它不在、但 `/data/zxyan/paper/opd/raw-zip/store-tool-20261222.zip` 在：先核 sha256 是 `8b07efd1bc874efdd77dd1908fb81a0659105add68def7bac13f27e62dd9b26c`，对上就 `python3 -m zipfile -e <这个 zip> /data/zxyan/paper/opd/tools/`，照它“第一次用”那一节跑完自检再做；对不上或自检没过就跳过，在第一次汇报里说。两样都不在就跳过。做之前先看 `/data/zxyan/paper/opd/Transfer2me/` 下跑完的旧包：`md/` 里正式回传和补充卷都在、结果目录还在 `/data` 的，就在它的 `MOVE.txt` 末尾加一行那个结果目录名（写法如 `probe-v10-17`）；补充卷还没打的先不加，在第一次汇报里说一句。**v10.49.1 的结果目录照原名、照原来的相对路径搬，别改名**：本包开机要读里面的 `_probe/v1047-effective.json`，搬到 `/mnt` 以后也找得到。出错不耽误本包：记下最后 30 行，照常进场。除这个工具以外，不用任何别的办法删 `/data` 上的东西。
- `prepare` 报 `blocked` 时把输出原样报给我，不自己改路径。解压后先完整读一遍 `VERSION`（`v10.50.1 2026-12-29`）、`probe/README.md` 与 `probe/云端改代码指南.md`，不一致时先告诉我。`probe/README.md` 第 5 节列的任务链若与 `probe/probe.yaml` 不符，停下报告，不按旧表启动。小毛病你可以当场修，只照 `云端改代码指南.md`；旧包那套自修复的办法本包不用。
- **tmux 会话**（`SES`）：`paper-v10-50-1`。

## 三、起 orchd、任务顺序、自修复与时限

- 照骨架第二节跑 `orchd.py init --td $TD --manifest $PKG/state/manifest.json --pkg $PKG --runtime $RT …`，`init` 后立刻登记 `mainguard`：
  ```bash
  NONCE=MG-$(date +%s)-$RANDOM; echo "主窗登记暗号 $NONCE"
  python3 -I $S/mainguard.py register --td $TD --nonce $NONCE --prompt $PKG/probe/主窗开工语.md
  python3 -I $S/mainguard.py status --td $TD
  ```
- **本包问：同一个学生、同一串题、同一个配方，同样练 100 次更新，另外两种放法各要几小时、几卡时。**接 v10.49.1，题、次序、种子、配方都和它相同；8K，每次更新 30 题 × 8 答 = 240 条，思考模式、温度 1，都不用投机解码。细则在 `probe/README.md` 第 1、2 节。
  - `y-r1`：我们的加速版（稿里的 `\sys+`），只练前 20 次，不存盘、不评。它是尺子：和 v10.49.1 那条的同几次比一比，看两包的机器状态能不能放进同一张表。
  - `w-s1`：整份教师搬进搬出：学生用完八张卡整份让出，32B 教师装上来四份（每份跨两张卡）打分，打完再整份换回去。练 100 次。
  - `st-s1`：对手，原样的 `slime-static` 3/3/2：三张卡练学生，三张卡写回答，教师常驻两张卡。练 100 次，我们的改动一样都不加。
  - 后两条都在第 30、60、100 次更新后存盘；练完当场评第 100 次的那一份（256 道留出题）。两条都评完，再各评一次第 30 次的，只报数。
  - 任务链：P-BASE / P-STORE → P-ISO（iso、p0）→ GISO → P-SPLIT → P-BOOT（t1、boot-plus、ev-boot-plus、boot-w、ev-boot-w）→ GBOOT → `P-LONG-Y-R1 → P-LONG-W-S1 → P-EVAL-W-S1 → P-LONG-ST-S1 → P-EVAL-ST-S1 → P-EVAL-EARLY` → P-COMPLETE → P-RT（RF）→ P-CLEAN；P-CLOCK 是时钟档，只交已有材料。两道门无默认放行。
  - **开机 `P-BOOT`**（估约 1.3 h，读到 v10.49.1 的锁少约 0.8 h；单格上限 3.7 h）：`t1` 不上卡，核登记、磁盘、代码锁和题序；然后先读 v10.49.1 的锁，读到就不用再过加速版的门；整份搬用真的 32B 教师练两次更新，存一份盘，转成 HF，八张卡读回来打分，同时核搬来搬去的字节，至多起两次。中间有几段显卡空着在转换、在核对、在重起，不是卡死。
  - **开机以后看这张表**（门的原话在 `_probe/gate-GBOOT.json`；加速版用哪一版在锁 `_probe/v1047-effective.json` 的 `actual`；整份搬起不起在 `_probe/v1049-w-startup.json` 的 `decision`）：

    | 你会看到 | 意思 | 你做什么 |
    |---|---|---|
    | `GBOOT` 是 `pass`，锁里是 `plus`，整份搬的 `decision` 是 `pass` | 登记的那一套，三条都跑 | 不用做什么 |
    | `boot-plus`、`ev-boot-plus` 记 0，写着 `not needed` | 读到了 v10.49.1 的锁，用不着再过这道门。这不是没过 | 不用做什么 |
    | `pass`，锁里是 `base` | v10.49.1 实跑的就是基础版，或者没读到它的锁、自己的门两次没过。`y-r1` 用基础版，三条照跑照判 | 记一行 `note`，当次汇报第一行写明 |
    | `pass`，整份搬的 `decision` 是 `blocked` | 只有 `w-s1` 不起（记 −2，`missing` 里写明缺什么），`y-r1`、`st-s1` 照跑 | `y-r1` 在练的一个小时里照下面小修的规矩修 `boot-w`；修好以后照“补跑一格的命令”做 |
    | `GBOOT` 停着（`hold`） | `t1` 没过，或锁写不出来 | 照小修的规矩修，修好以后 `python3 -I $S/orchd.py retry --td $TD P-BOOT`。修不了就不动：90 分钟没有新的一趟，门自己判 `fail`，长跑都不起，直接交正式回传 |

    锁写好以后只读：不改、不删、不重跑开机格换一版。
  - **断了、慢了由程序自己办，不用你动手**：第 40 次更新以前断的，剩下的时间放得下它和后面的格就从头再起一次，只此一次；这一包排得满，过了开头几小时多半放不下，那时程序直接往下跑，也是照规矩。第 40 次以后断的不再练，写到断的那一次，照样评；永远不从存盘接着练。每条有自己的钟（`y-r1` 1.3 小时，`w-s1` 6.5 小时，`st-s1` 10.5 小时；开得晚会自己缩短），到点做完手上这一次就存盘、交出，也算数。一条坏了不挡另一条，也不挡回传。
  - **练到底了却记 `cell_state` 0**：只是某一样凭据没读到，照样评、照样带回，本机来定，不要为它重跑。
  - **数字好不好看不归云端管**：判词只由本机按登记好的判式出，不因为 KL 高低或快慢停格、重跑、改配方，谁快谁慢都照跑完。格表、时限、覆盖文件主窗一律不改。
  - **复用既有产物**：新栈起点 `c0`（`/data/zxyan/model/Qwen3-4B-torch_dist-es20261202-1`）与冻结批（`/data/zxyan/opd-runtime/frozen/v10.4/`）由 `P-ISO/p0` 核对哈希与路径表，缺件报错不自建。
- **门 `hold` 与当场小修（严格照 `probe/云端改代码指南.md`；只经 `probe/scripts/common/cloudfix.py` 这一条路）**：
  1. 门不设默认值；遇到状态码 `-1`（崩溃、卡死、启动即退、等资源超 120s、交接缺件、关口中止、题文件核对失败）时，判门任务原地每 60 秒轮询 `hold`（写 `_probe/hold-<门>.json`，不退出）。状态码 `0`（必须带证据）是有效定局，**绝不许修**。
  2. 格子、门前的步骤、计分或回传因执行故障失败、又是小毛病的，你不需等我，当场修。**每次心跳看一眼 `$RT/results/probe-v10-50-1/_probe/cloudfix/` 里有没有新的 `REQUEST-*.json`**（同时会有一条 orchd 报警）：调度件正停在那一格等你，**15 分钟内**没人认领就照原来的规则往下走。认领用 `cloudfix.py begin`，在它给的副本里改，填完 `FIX.md` 再 `apply`；换进去以后它自己重跑这一格。`P-RT` 正在打包时不要 `apply`，等它打完；真换了就重打一次。不打算修就马上 `decline`，省下等待。每条命令的写法和一个完整的例子在指南第 2、3 节，限额由工具自己数。orchd 自动开的修复窗也照这一套，同时只许开一条。
  3. 会改变被计时的程序、跑什么跑多少跟谁比、或者判据和算式的，一律不修：`decline` 并写清病因和你认为对的值，留给下一版。门还在 `hold` 的写 `_probe/gate-decide-<门>.json`（`{"verdict":"fail","why":"..."}`），并记 `difficult.py new`。只有 `P-BASE` 不过时才整包停下等我。
  4. **停多久**：门一停住，`_probe/hold-<门>.json` 的 `why` 是原因、`left` 是还剩几分钟；心跳里 `gate-<门>` 那一行、`orchd` 任务 `P-GATE-<门>` 的日志是同一句。修好以后照下面“外来进程铁律”里写的改名重派，剩余时间从新的一趟结束重新算。90 分钟没有新的一趟起来，门判 `fail`（`GISO` 写 `giso_repair_wait_spent`；`GBOOT` 写 `gboot_repair_wait_spent`），直接交正式回传。只有别人占着卡（`giso_cards_busy`）不受 90 分钟管，等到第 18 小时。
  5. **包里的文件只经 `cloudfix.py` 改**，格表、时限、清单和名单外的文件一律不动。没登记的改动会让下一格停队；不要自行重录防改锁来代替证据。改了什么由回传自动带回，供本机逐件复核；你再记一行修过哪几条：`python3 -I -B $PKG/probe/scripts/common/probe_run.py note "一句话"`。
  6. **串行账本**：同一结果根里换代码只有登记过的小修这一条路；不手改账本、不混格、不借旧票，不能用替身补证。
- **v10.50.1 的余时、存盘与失败说明卡（`probe/README.md` 第 3、4、5、8 节，先读）**：
  1. **时间**：估计合计约 16.7 h，读到 v10.49.1 的锁约 15.9 h（开机约 1.3 h，尺子约 1.0 h，`w-s1` 连评测约 5.6 h，`st-s1` 连评测约 8.1 h，两条的第 30 次约 0.7 h），另加开工、进出场和回传。第 16 小时起不开新格，第 18 小时由 P-CLOCK 强制交回已有材料。时间不够时先不做的是 `P-EVAL-EARLY`。单格上限是防卡死用的，不是计划。没跑记未跑，写明缺哪格，不拿别的格顶替。
  2. **外来负载不用管**：机器受载只记录，不等、不重跑、不作废，照跑。不要写任何放行文件。
  3. **存盘与磁盘**：`w-s1`、`st-s1` 各存三份，开机格一到两份，共 7 到 8 份；断了再起的那一趟会多留一份，至多 10 份，约 107 GB，跑完以前都留在 `/data`。编排器空闲低于约 215 GB 时一个新任务都不派，所以**起 orchd 以前 `/data` 至少空 347 GB**（第二节代码块最后一行会量）：不够先照第二节“换包时”搬旧结果，搬完还不够就停下，把 `df` 的原样输出告诉我。**两条的第 100 次存盘（提前停了的，是它最后一份）一月还要用来测公开题，任何时候都不要手工删。**半路盘不够，只有 `probe/README.md` 第 5 节那条 `spare` 命令列出来的可以手工删，别的一份不动。
  4. **每个上卡的格进场时自己量八张卡**：哪张还占着 1,024 MiB 以上就等，最多 10 分钟；还不空就记 `-1`、不起跑。先记下是谁占着，清掉以后照下面“补跑一格的命令”做。
  5. **`/data/zxyan/opd-runtime/frozen/v10.4`（2.8 GB）要在 `/data` 上**，缺了 `P-ISO/p0` 不过，整包停在 `GISO`：从 `/mnt/icd-sys/zxyan/` 下原样拉回，再照下面“外来进程铁律”里写的改名重派。
  6. **看着像错、其实不用管的几行**：见 `probe/README.md` 第 8 节末尾，共六条。另外三条：`w-s1` 每次更新里八张卡的显存会整片空出来再装满两回，那是学生和教师在换手，不是卡死；`st-s1` 的两张教师卡大半时间空着，对手本来就这样；`y-r1` 里会有些卡在打分、有些还在写回答，两件事同时在做，不是卡死。
  7. **失败说明卡与代理说明入口**：每个状态不是 `1` 的格、没放行的门、被跳过的任务，代码当场写失败说明卡。**打 `RF` 之前**用 `failure_cards.py list / show / note` 给每张卡补写具体原因与依据（拿不准就写“没能核实”，不要猜）。主窗如需另写排查笔记，只许用 `python3 -I -B $PKG/probe/scripts/common/probe_return.py agent-note add <文件> --title "<标题>"`（合计上限 6 万字，自动脱敏并入 `agent-notes.md`）；补充数据目录只许用 `probe_return.py supp --in <目录> --tag <标签>`，**严禁手工打包 docx/tar**。
- **补跑一格的命令**（只在正式回传打出以前用；第 16 小时以后不再开新格）。外面的原因弄坏的格（卡被别的进程占着、磁盘满、网络断、进程被外面杀掉、机器重启），原因清掉以后你自己补跑一次，不用等我；程序自己的错先照上面的小修办法；显存或内存不够、慢、数字不好看，不补跑，照记。同一个原因死过两次的长跑，发射器拒绝第三次（退出码 66）：下面的命令先清那个记号，再重派。能补的只有：开机格，评测，没起过的长跑，第 40 次更新以前断了而程序还没再起过的长跑。过了的格不会重跑；要等卡空出来，所以在两条长跑之间才会真的起。
  - 开机格（`GBOOT` 还停着的时候）：`python3 -I $S/orchd.py retry --td $TD P-BOOT`
  - 整份搬的开机格修好以后，连它的长跑：`python3 -I -B $PKG/probe/scripts/exp/opd6/cell_guard.py shortcircuit-clear --dir $RT/results/probe-v10-50-1/_probe/shortcircuit; for t in P-BOOT P-LONG-W-S1 P-EVAL-W-S1 P-EVAL-EARLY P-COMPLETE P-RT; do python3 -I $S/orchd.py retry --td $TD $t; done`
  - 3/3/2：`python3 -I -B $PKG/probe/scripts/exp/opd6/cell_guard.py shortcircuit-clear --dir $RT/results/probe-v10-50-1/_probe/shortcircuit; for t in P-LONG-ST-S1 P-EVAL-ST-S1 P-EVAL-EARLY P-COMPLETE P-RT; do python3 -I $S/orchd.py retry --td $TD $t; done`
  - 尺子：`python3 -I -B $PKG/probe/scripts/exp/opd6/cell_guard.py shortcircuit-clear --dir $RT/results/probe-v10-50-1/_probe/shortcircuit; for t in P-LONG-Y-R1 P-COMPLETE P-RT; do python3 -I $S/orchd.py retry --td $TD $t; done`
  - 只补一次评测（以整份搬为例，3/3/2 把 `W` 换成 `ST`）：`for t in P-EVAL-W-S1 P-EVAL-EARLY P-COMPLETE P-RT; do python3 -I $S/orchd.py retry --td $TD $t; done`
- **外来进程铁律（绝不自己杀进程）**：
  - **主窗与任何子窗绝不执行 `kill`、`pkill` 或全局 `ray stop` 关非本包进程**。
  - `P-ISO/iso` 只自己核外来 GPU 进程、NUMA 与交换区，它**不停表等人**，处理器忙只记不拦。`iso` 记 0 时 `GISO` 会 `hold`：把 `preflight.json` 的 `blocking_findings` 原样报给我。`P-ISO/p0` 报 `NEED-ENV.md` 时同样原样报给我。**占用清掉、缺件补齐以后你自己接着跑，不用等我**：先把 `$RT/results/probe-v10-50-1/P-ISO/iso/r1.final.json` 改名为 `r1.final.old.json`（没过的是 `p0` 就改 `P-ISO/p0/` 下同名的那一件；两格都没过就两件都改名），再 `python3 -I $S/orchd.py retry --td $TD P-ISO`；不改名直接 `retry`，程序会当它做完了跳过，`GISO` 就一直停着。`GISO` 每分钟自己重判，不用动它。
- **独占核与时限（等人不停表：第 16 小时停开新格，第 18 小时强制交回）**：
  - GPU 任务均已配好 `cpu_bind: gpu-numa, cpu_exclusive: true, cpu_count: 176`，不要改动。
  - 按 `probe/README.md` 的回传流程操作，任务与回传触发点见 `probe/probe.yaml`。

- **判了 `fail`、正式回传也交了，毛病后来修好了：从头再起一趟。** 同一个结果目录不能再用：正式回传交过以后，编排器不再恢复任务。

  1. 等 `P-RT`、`P-CLEAN` 都到终态，`nvidia-smi` 上一个进程都没有，再关掉守护窗：`tmux kill-window -t paper-v10-50-1:orchd`。
  2. 三个目录改名，什么都不删：
     ```bash
     R=$RT/results/probe-v10-50-1; unset PROBE_RET_DIR n     # 窗口里可能还留着别的包的，先清掉
     eval "$(python3 -I -B $PKG/probe/scripts/common/cloud_paths.py env | grep '^export PROBE_RET_DIR=')"     # 从路径表重取
     # 三个目录都在、回传目录是这个包的，才动手；.r1 已经在就用 .r2，不许覆盖
     if [ "${PROBE_RET_DIR##*/}" = Transfer2me-V10.50.1 ] && [ -d "$PROBE_RET_DIR" ] && [ -d "$R" ] && [ -d "$TD" ]; then n=1; while [ -e "$R.r$n" ] || [ -e "$PROBE_RET_DIR.r$n" ] || [ -e "$TD.r$n" ]; do n=$((n+1)); done; mv "$R" "$R.r$n" && mv "$PROBE_RET_DIR" "$PROBE_RET_DIR.r$n" && mv "$TD" "$TD.r$n" && echo "三个旧目录都叫 .r$n"; else echo "什么都没动：路径表没读到，或三个目录不全（回传目录 $PROBE_RET_DIR）。查清以后从第一行重来"; fi
     # 用 cloudfix.py 改过包里文件的，把改动的账带上；没改过的，这一行什么也不做
     [ -z "${n:-}" ] || [ ! -d "$R.r$n/_probe/cloudfix" ] || { mkdir -p "$R/_probe" && cp -a "$R.r$n/_probe/cloudfix" "$R/_probe/"; }
     ```
  3. 从本节开头的 `orchd.py init` 做起；第二节的解压、进场不重做。钟从头算。共享内存里上一趟留下的直传文件不用管，包自己会改名。
  4. 前面的回传（`….r1`）留着，两次都交；第二次开头记一行：上一次停在哪道门、为什么、修了什么。

## 四、存放与清理（`P-CLEAN` 排在正式回传之后，受最终锁保护）

- `P-STORE`（`P-ISO` 之前）按 `probe/storage-plan.json` 把需要的模型与训练数据归位到 `/data/zxyan/model/`、`/data/zxyan/DATA/`，旧回传与 `orch-*` 归位；`model/` 里点名旧模型核对指纹相符才移入待删区（`P-CLEAN` 前随时可用 `python3 -I -B $PKG/probe/scripts/cloud/layout.py restore --apply` 挪回）。
- `P-CLEAN` 排在 **`P-RT`（正式回传 `RF`）之后**，由最终锁把关：只有正式归档已完成、任务全部到终态、无 `_probe/hold-*.json`、无在修（`_probe/selfheal-active.json`）且无本包残留进程时才真删，否则只写计划退 `0`。**本包不晋升检查点，两条长跑和开机格的存盘都留在结果目录里；v10.11 的两个终点目录、v10.13 的 `P-LONG-A`、`P-LONG-L` 整个结果目录（`$RT/results/probe-v10-13/` 下，含存盘、`steps-norm.jsonl`、`train-args.txt`）及其它旧结果根任何情况下都不许手工删、不许手工挪**；删留表不符时报告，不手工补删。清理运行期间不要同时执行回传或补充回传命令。你和子窗严禁手动删挪 `/data/zxyan` 下的任何东西；唯一的例外是研究者 12-22 要求的存储小工具（第六节），它自己核对、自己记账，旧结果根也只由它搬。

## 五、正式回传、心跳与问题记录

- **正式回传**：全部写到 `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.50.1/`。**本包不设分段回传**：正式回传 `RF` 由 `P-RT` 打出（估计 3 到 6 卷，至多 20 卷），`P-CLOCK` 在第 18 小时（64,800 s）强制归卷当时已有材料（打卷时正好有一格在写记录就会打不成，它隔 60 秒自己再试，至多三次，不用管；`md/` 里可能留下没算数的几卷，以 `RETURNED-clock.json` 的 `files` 为准），不作正式验收；七检、读回后才记正式完成。清理之后另有一小份 `PURGE`（不超过 3 万字），也要交给我。若打包时报“超限”，代码会先把各卷原样存进 `retained-RF`（或 `retained-PURGE`）并指出最大的文件：把这条输出原样报给我，不要自己删字段重打。`RF`、`PURGE` 以及任何 `Rfix` 打出时，把文件名和字数告诉我。回传按 `probe/RETURN-REQUIREMENTS.md` 与 `probe/probe.yaml` 的触发点执行；不另开回传窗或验收窗。
- **多做一步：把打好的卷另存成 docx**（总控窗 12-29 11:02 加；研究者只能用 docx 取回传）。正式回传打完以后跑一次；后来又出了补件（`supp-*`）、`Rfix` 或 `PURGE`，再各跑一次，同名的会盖掉重写。它只读 `md/` 里已经打好的卷，一个字不改地另存到 `/data/zxyan/paper/opd/Transfer2me/docx/`，几秒钟 CPU，不用显卡；原卷留着不动。别处写的“严禁手工打包 docx/tar”说的是自己拼的包，这一步不算。跑完把 `docx/` 里属于本包的文件名列给研究者。它失败了不影响回传，把原文告诉研究者就行，不用修。

```bash
T=/data/zxyan/paper/opd/tools/docx; R=/data/zxyan/paper/opd/Transfer2me; mkdir -p "$T"
echo "9e39a5b0f41f679d804765eed5a3d0b810e56d5cae2e4586665b744afd2d45d4  $T/ret_docx.py" | sha256sum -c --quiet 2>/dev/null || cat > "$T/ret_docx.py" <<'RET_DOCX_END'
#!/usr/bin/env python3
"""ret_docx.py：把打好的回传卷原样另存一份 docx（一行一段，一个字不改），给只能取 docx 的研究者用；同名再放一份 txt。
用法：python3 -I ret_docx.py <放着回传 .md 的目录> <放 docx 的目录>
只用标准库；原卷只读；写完逐份读回来和原卷比，不一样就不留那一份，退出码 1。"""
import re, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape, unescape

X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
P, O = "http://schemas.openxmlformats.org/package/2006/", "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
W, A = "http://schemas.openxmlformats.org/wordprocessingml/2006/main", "application/vnd.openxmlformats-officedocument.wordprocessingml."
PARTS = {
    "[Content_Types].xml": f'{X}<Types xmlns="{P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        f'<Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="{A}document.main+xml"/>'
        f'<Override PartName="/word/styles.xml" ContentType="{A}styles+xml"/></Types>',
    "_rels/.rels": f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}/officeDocument" Target="word/document.xml"/></Relationships>',
    "word/_rels/document.xml.rels": f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}/styles" Target="styles.xml"/></Relationships>',
    "word/styles.xml": f'{X}<w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Consolas" w:eastAsia="SimSun" w:hAnsi="Consolas"/>'
        '<w:noProof/><w:sz w:val="14"/></w:rPr></w:rPrDefault></w:docDefaults></w:styles>'}


def para(line):
    return '<w:p><w:r><w:t xml:space="preserve">' + escape(line).replace("\t", '</w:t><w:tab/><w:t xml:space="preserve">') + "</w:t></w:r></w:p>"


def back(path):
    x = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    one = lambda p: "".join("\t" if q == "<w:tab/>" else unescape(re.sub(r"<[^>]+>", "", q)) for q in re.findall(r"<w:t [^>]*>[^<]*</w:t>|<w:tab/>", p))
    return "\n".join(one(p) for p in re.findall(r"<w:p>.*?</w:p>", x))


def main(src, dst):
    src, dst, bad = Path(src), Path(dst), 0
    vols = sorted(p for p in src.glob("*.md") if p.is_file() and p.name != "README.md")
    if not vols:
        raise SystemExit(f"没有回传卷：{src}")
    dst.mkdir(parents=True, exist_ok=True)
    for v in vols:
        t, out = v.read_bytes().decode("utf-8"), dst / (v.stem + ".docx")
        (dst / (v.stem + ".txt")).write_bytes(t.encode("utf-8"))
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for name, body in PARTS.items():
                z.writestr(name, body)
            z.writestr("word/document.xml", f'{X}<w:document xmlns:w="{W}"><w:body>' + "".join(map(para, t.split("\n"))) + "<w:sectPr/></w:body></w:document>")
        ok = not re.search(r"[\x00-\x08\x0b-\x1f\ufffe\uffff]", t) and back(out) == t
        bad += not ok
        print("OK  " if ok else "不一样，删掉：", out.name, len(t), "字")
        if not ok:
            out.unlink()
    print(f"共 {len(vols)} 份，在 {dst}；docx 能直接下载就取 docx，只能复制就打开同名的 txt 全选复制")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
RET_DOCX_END
if echo "9e39a5b0f41f679d804765eed5a3d0b810e56d5cae2e4586665b744afd2d45d4  $T/ret_docx.py" | sha256sum -c; then python3 -I "$T/ret_docx.py" "$R/Transfer2me-V10.50.1/md" "$R/docx"
else echo "STOP 小工具抄坏了，没有跑；把这一行告诉研究者"; fi
```

- **回传要求写在包里**：`P-COMPLETE` 核三条的身份、存盘、逐题结果、每次更新的时刻、题和核数读数齐不齐，不齐也不拦别的格；回传清单是一张机器可读的表（`probe/RETURN-REQUIREMENTS.md`），收尾时代码再逐项自检，缺件在失败总览和 `MISSING.tsv` 里点名（每次都有三行全局缺件 transfer/entry、transfer/exit、operations/operator，不是故障，不用查），照常回传，不要为补缺件改代码（回传程序自己崩了除外：那是小毛病，照第三节修，再把 `apply` 印出的命令敲一遍）。
- **`P-RT` 失败怎么办**：`P-RT` 一失败，`orchd` 当场报警、自动开修复窗，不用等第 18 小时。先看它的退出码和 `md/`：

  - **退出码不是 0，日志写着缺哪一件**：这一次没打成，没有可搬的卷。补齐或修好以后 `python3 -I $S/orchd.py retry --td $TD P-RT`。到第 18 小时还没有正式回传，`P-CLOCK` 强制交一份（凭据 `RETURNED-clock.json`，只搬它的 `files` 列出的）。开机格没过也是一份平常的回传，不用另外处理。
  - **退出码 1，`md/` 里没有卷**：回传程序自己崩了。看 `P-RT` 日志最后一段，照第三节用 `cloudfix.py` 修一次。20 分钟修不好就不修了，跑 `python3 -I -B $PKG/probe/scripts/common/probe_return.py build --forced`：它绕开收尾时的判分重算，把手上的材料打成完整的卷（留 `RETURNED-clock.json`），当天交给我，说一句“这份是 forced”。
- **5 分钟心跳与看板**：心跳每 5 分钟写 `$RT/results/probe-v10-50-1/_probe/heartbeat.json`（含门等待与训练进度的 `cell-<任务>-<格>` 已起状态；查当前在等什么，看这个文件和 `_probe/hold-*.json`）。看板 `python3 -I $PKG/scripts/dash.py collect --td $TD &` 与 `python3 -I $PKG/scripts/dash.py serve --port 30390 &`，起不来记一行 `note` 即可。
- **问题记录（六要素必带）**：遇到的每一个问题当场用 `python3 -I -B $PKG/probe/scripts/common/probe_run.py note --who <窗名> "位置=... | 现象=... | 首错原行=... | 处置=... | 结果=... | 建议=..."` 记一行；若 `notes.md` 超 30 行，`P-RT` 前浓缩重记在末尾。

- **顺手取一条显存曲线（只读，约一分钟，不用显卡、不改包）**：正式回传打完，`P-CLEAN` 也跑完了，或者不用再等它了，跑一次；要赶在“搬走本包的结果”前面。`P-CLEAN` 正在跑就等它跑完。它从 v10.48 跑完的 `y2` 格里取 0 号卡的显存记录，约 0.5 MB，论文图 3 用；那几格取不到，就取 v10.49.1 那条 `y-s1` 长跑开头的 50 分钟。再数两条长跑（v10.49.1 的 `y-s1`、本包的 `y-r1`）里教师每一趟读了多少词元，约 15 KB。

```bash
(
e='/data/zxyan/paper/tmp/v10.50.1-20261229/paths.env'; [ -e "$e" ] && . "$e"
[ -n "$RT" ] && [ -n "$PKG" ] || { echo "STOP 没有 RT 和 PKG：先 source 第二节写出的 paths.env"; exit 0; }
U=$(dirname "$RT"); N=$U/paper/tmp/v10.50.1-mem48-$(date +%m%d%H%M%S)
python3 -I -B - --results "$RT/results" --results "/mnt/icd-sys/$(basename "$U")/opd-runtime/results" --out "$N" <<'PY'
"""One GPU's memory over time in one cell of the complete version, for the paper's memory figure. Reads mem-sample.csv of the timed cells of v10.48; if none can be
read, the first 3,000 s of the long run of v10.49.1. PASSES.tsv: how many tokens every pass of the teacher held in the long runs of the complete version.
Changes nothing, ends with exit code 0. CANDIDATES.tsv says of every folder looked at what became of it."""
import argparse, json, os, re, signal

WHERE = (("probe-v10-48", r"region-8k-y2-b\d+", None), ("probe-v10-49-1", r"y-s\d+", 3000.0))      # folder of the package, cell, seconds kept

LONG = ("probe-v10-49-1", "probe-v10-50-1")

def places(roots, name):                                         # the store tool puts a copy that differs from an older one into <name>.moved-<time>
    out = []
    for r in roots:
        try: have = sorted(os.listdir(r))
        except OSError as e: out.append((r, None, "结果目录打不开：%s" % type(e).__name__)); continue
        hit = [h for h in have if h == name or h.startswith(name + ".moved-")]
        out += [(os.path.join(r, h), os.path.join(r, h), "") for h in hit] or [(os.path.join(r, name), None, "没有这个目录")]
    return out

def runs(top, cell):
    for task in sorted(os.listdir(top)):
        d = os.path.join(top, task)
        for name in sorted(os.listdir(d)) if os.path.isdir(d) else ():
            if re.fullmatch(cell, name) and os.path.isdir(os.path.join(d, name)):
                for run in sorted(os.listdir(os.path.join(d, name)), reverse=True):
                    if re.fullmatch(r"r\d+-a\d+", run): yield task, name, run, os.path.join(d, name, run)

def one(top, d, keep):                                           # (header and the rows of card 0, how many updates) or the reason why not
    m, s = os.path.join(d, "mem-sample.csv"), os.path.join(d, "opd6-result.json")
    for p in (m, s):
        if not os.path.isfile(p): return None, "没有 %s；目录里有 %s" % (os.path.basename(p), " ".join(sorted(os.listdir(d)))[:400])
        if not os.path.realpath(p).startswith(os.path.realpath(top) + os.sep): return None, "%s 是连到外面的链接" % os.path.basename(p)
    with open(s, encoding="utf-8") as f: steps = json.load(f)["phase"]["per_step"]
    if len(steps) < 5: return None, "只有 %d 次更新的时刻" % len(steps)
    with open(m, encoding="utf-8", errors="replace") as f:
        head = f.readline(); cols = head.strip().split(",")
        if "gpu" not in cols or "t" not in cols: return None, "表头不认得：%s" % head.strip()[:120]
        g, t, n, seen = cols.index("gpu"), cols.index("t"), len(cols), 0; rows = []; first = None
        for ln in f:
            c = ln.rstrip("\n").split(","); seen += 1
            if len(c) != n or c[g].strip() != "0": continue
            try: at = float(c[t])
            except ValueError: continue
            first = at if first is None else first
            if keep is None or at - first <= keep: rows.append(ln if ln.endswith("\n") else ln + "\n")
    if len(rows) < 100: return None, "0 号卡只有 %d 行，全表 %d 行" % (len(rows), seen)
    return ([head] + rows, [{k: v for k, v in x.items() if k.startswith("t_")} for x in steps[:12]]), "取到 %d 行" % len(rows)

def passes(d):                                                   # a line an update: the tokens of its passes, card by card (several passes of one card joined by +)
    p = os.path.join(d, "lane-proof.jsonl")
    if not os.path.isfile(p): return None, "没有 lane-proof.jsonl"
    out = []
    with open(p, encoding="utf-8", errors="replace") as f:
        for ln in f:
            try: x = json.loads(ln)
            except ValueError: continue
            if isinstance(x, dict) and x.get("kind") == "lanes" and isinstance(x.get("per_gpu"), dict):
                out.append((x.get("step"), x.get("valid"), ",".join("%s:%s" % (g, "+".join(str(int(t["tokens"])) for t in v["worker_timings"])) for g, v in sorted(x["per_gpu"].items()))))
    return (out, "取到 %d 次更新的趟" % len(out)) if out else (None, "lane-proof.jsonl 里没有一次更新")

def main(a):
    out = os.path.realpath(a.out)
    if os.path.exists(out) or any((out + os.sep).startswith(os.path.realpath(r) + os.sep) for r in a.results): return "STOP 输出目录已经有了，或者在结果目录里：换一个新的"
    signal.signal(signal.SIGALRM, signal.default_int_handler); signal.alarm(a.seconds)
    log, got = [], ""
    try:
        for pkg, cell, keep in WHERE:
            for shown, top, why in places(a.results, pkg):
                if top is None: log.append((shown, "-", why)); continue
                n = 0
                for task, name, run, d in runs(top, cell):
                    n += 1
                    try: have, why = one(top, d, keep)
                    except (OSError, ValueError, KeyError, TypeError) as e: have, why = None, "%s：%s" % (type(e).__name__, str(e)[:160])
                    log.append((shown, "%s/%s/%s" % (task, name, run), why))
                    if have and not got:
                        os.makedirs(out); to = os.path.join(out, "%s--%s--%s--" % (task, name, run))
                        with open(to + "mem-sample.csv", "w", encoding="utf-8") as f: f.writelines(have[0])
                        with open(to + "steps-t.json", "w", encoding="utf-8") as f: json.dump(have[1], f)
                        got = "%s %s/%s/%s，%s" % (pkg, task, name, run, why); break
                if not n: log.append((shown, "-", "里面没有要找的格；有 %s" % " ".join(sorted(os.listdir(top)))[:300]))
                if got: break
            if got: break
    except KeyboardInterrupt: log.append(("-", "-", "没看完就停了（满了 %d 秒，或者按了 Ctrl-C）" % a.seconds))
    held, some = [], ""; signal.alarm(a.seconds)
    try:
        for pkg in LONG:
            for shown, top, why in places(a.results, pkg):
                if top is None: log.append((shown, "-", "趟：" + why)); continue
                n = 0
                for task, name, run, d in runs(top, r"y-[a-z0-9-]+"):
                    if not task.startswith("P-LONG"): continue
                    n += 1
                    try: have, why = passes(d)
                    except (OSError, ValueError, KeyError, TypeError) as e: have, why = None, "%s：%s" % (type(e).__name__, str(e)[:160])
                    log.append((shown, "%s/%s/%s" % (task, name, run), "趟：" + why))
                    held += [(pkg, name, run) + r for r in have or ()]
                if not n: log.append((shown, "-", "趟：里面没有我们的长跑"))
    except KeyboardInterrupt: log.append(("-", "-", "趟：没看完就停了"))
    signal.alarm(0); os.makedirs(out, exist_ok=True)
    if held:
        with open(os.path.join(out, "PASSES.tsv"), "w", encoding="utf-8") as f: f.write("package\tcell\trun\tupdate\tvalid\ttokens_by_card\n" + "".join("\t".join(map(str, r)) + "\n" for r in held))
    some = "；长跑每趟的词元数取到 %d 次更新" % len(held) if held else "；长跑每趟的词元数没取到"
    with open(os.path.join(out, "CANDIDATES.tsv"), "w", encoding="utf-8") as f:
        f.write("folder\tcell\twhat_became_of_it\n" + "".join("\t".join(HIDE.sub(r"\1<user>", str(x)).replace("\t", " ").replace("\n", " ") for x in r) + "\n" for r in log))
    return ("ALL WELL" if got and held else "PARTLY") + (" 取自 " + got if got else " 显存曲线没取到") + some + ("" if got and held else "；看过 %d 处，原因都写进了 CANDIDATES.tsv" % len(log))

HIDE = re.compile(r"(/data/|icd-sys/)[^/\s'\"]+")
ap = argparse.ArgumentParser()
ap.add_argument("--results", action="append", required=True); ap.add_argument("--out", required=True); ap.add_argument("--seconds", type=int, default=120)
try: line = main(ap.parse_args())
except (Exception, KeyboardInterrupt, SystemExit) as e: line = "STOP %s %s" % (type(e).__name__, str(e)[:160])
print(HIDE.sub(r"\1<user>", line), flush=True)
raise SystemExit(0)
PY
[ -s "$N/CANDIDATES.tsv" ] || exit 0
nice -n 19 python3 -I -B "$PKG/probe/scripts/common/probe_return.py" supp --in "$N" --tag mem48 || echo "STOP 取到了，没打成包：把上面的原文写进回传说明"
D=$U/paper/opd/tools/docx/ret_docx.py; R=$U/paper/opd/Transfer2me
if [ -s "$D" ]; then python3 -I "$D" "$R/Transfer2me-V10.50.1/md" "$R/docx" | tail -n 2; else echo "docx 的小工具还没写出来：把本节“另存成 docx”那一步再跑一次"; fi
exit 0
)
```

  看它印的那一行：`ALL WELL` 是两样都取到了；`PARTLY` 是有一样没取到，原因它自己写进了文件，不补跑、不去找。这两种都会接着打包，再印一行“补充回传已打”。`STOP` 是没跑成或者没打成包：不修、不重跑，把那一行抄进回传说明，接着往下做。它自己满 4 分钟就停；满 5 分钟还没动静，按一次 Ctrl-C，不会坏东西。文件在回传目录的 `md/` 里，名字以 `supp-mem48-` 开头；这一步末尾顺手把 `docx/` 也补齐了，把 `docx/` 里 `supp-mem48-` 开头的那一份和正式回传一起给研究者。

## 六、出场（正式回传生成并核验、`P-CLEAN` 也做完之后；用时不计入任何实验计时）

- 前提：第二节第 0 步的首次上云检查（`probe/stage/FIRST-TRIP.md`）已通过；**没通过就不做出场**，结果留在 `/data/` 下原处，并在回传说明里写一句“首次上云检查未通过，结果未迁到对象存储，留在本地”。本账号还有别的实验在写 `/data/` 时也先不做。
- 只跑下面三条：`plan-out`、`out`（都带本轮结果目录的 `--only`；本包不晋升学生，没有模型目录要迁；7 到 10 份存盘随结果目录一起迁，约 75 到 107 GB），最后 `clean-inputs` 只预览（本版工具不执行删除，`--yes` 会被拒绝；要腾空间把预览清单报给我）。**主窗不跑 `clean-outputs`**——它只由研究者在确认上传队列已空、过了最短等待之后手动跑（`probe/stage/README.md`）。
- `out` 退出码 3（本轮范围迁完但有未决件）：把未决清单写进回传说明，不重试；其他非 0：停，原样报给我。`out` 的回读只说明当时读得到，不证明对象已持久化，所以 `/data` 上那一份不当场删。
- **搬走本包的结果**（研究者 2026-12-22 定）：补充卷也打完、`out` 通过之后，看 `/data/zxyan/paper/opd/tools/store/README.md` 在不在。在：照它“跑完一个包以后”那一节做，只给本包的结果目录；它要求离 `out` 至少 30 分钟，搬之前两边重新逐件核对，有一件对不上就一件不删。下一个包已经等着开工就不等，由下一个主窗换包时搬。不在：结果留在原处，在回传说明里写一句“存储工具还没装，结果已拷到对象存储，`/data` 上那一份没删”。

```bash
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.50.1-20261229   # 与第 0 步同一个回执目录（U 见第二节）
REL=$(python3 -I -B -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); a=d["account_root"].rstrip("/"); print(d["dirs"]["results"][len(a)+1:])' $PKG/probe/paths.json)   # 本轮结果目录（相对账号根）
python3 -I -B $PKG/probe/stage/stage.py plan-out     --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py out          --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py clean-inputs --receipt-dir "$STAGE_RECEIPTS"   # 只预览
```
