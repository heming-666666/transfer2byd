# 主窗开工语（探针包 v10.43.2；整段发给主窗）

> 用法：整段发给主窗。研究者只管第一节开头那张表里的路径；云端路径以 `probe/paths.json` 为准，不自行改写。第二至六节不在这里重复：照云端已装的 skill 通用骨架 `/data/zxyan/paper/skill/v10.43.2-20270104/multiagent.md`（开工第一步挪过去后的位置；旧位置 `/data/zxyan/multiagent.md` 留有符号链接）的第二至六节做。
>
> 这是本包唯一的主窗 Prompt。包里的 `skill/P-主窗调用.md`、`skill/P0-怎么开始.md` 只指向这一页（基座那两份写的是基座那一包，照发会去跑基座）。

请使用 multi-agent-orchestrator skill 执行以下任务。

- skill 路径：`/data/zxyan/.claude/skills/multi-agent-orchestrator/SKILL.md`（Claude Code 只在 `~/.claude/skills` 下找 skill，所以它留在原处；开工第一步把它的逐文件哈希存进 `/data/zxyan/paper/skill/v10.43.2-20270104/`）。**不升级、不降级**：版本必须正好是 `probe/base.json` 的 `skill_version`（`2.5.1`）。
- 优先级照 skill 的 R02：安全硬约束 > 包内 `probe/README.md`、`probe/云端改代码指南.md` 与 `state/manifest.json` > 本开工语 > skill 的其他默认做法。认为某条规则明显不合理时先照做，在汇报第一行写「需要你决定：……（已照规则继续）」。
- 路径前缀：`S=/data/zxyan/.claude/skills/multi-agent-orchestrator/scripts`。

> **排队次序（总控窗 2026-12-30 16:58 重排；和下面“开工以前”第 2 条、第二节开头“上一个包收了尾，才动手”不一样的地方，以这一段为准）**
>
> 研究者一次贴了几个包，让它们一个接一个跑：`v10.33-20261223`（已交回） → `v10.20.1-20261227` → `v10.37-20270104` → `v10.42-20261227` → `v10.48-20261228` → `v10.49-20261228` → `v10.50-20261229` → `v10.24-20261223` → `v10.49.1-20261229` → `v10.50.1-20261229` → `v10.49.2-20261231` → `v10.43.2-20270104`（**你**） → `v10.51.1-20261231` → `v10.54.1-20270101` → `v10.52.1-20270102` → `v10.32.2-20261230` → `v10.53-20270106`。`v10.33-20261223` 和 `v10.38-20261228` 早就跑完交回了，不用等它们。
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
see '这个包的 zip（没传，或者没传完）' paper/opd/raw-zip/v10.43.2-20270104.zip@7388454
see '底环境' paper/envs/envs/es-20261202-1/slime/bin/python
see '底环境里的判分那一份' paper/envs/envs/es-20261202-1/eval/bin/python
see '冻结批' opd-runtime/frozen/v10.4
see '学生的起点' model/Qwen3-4B-torch_dist-es20261202-1
echo "看完了：$([ $ok = 1 ] && echo 都在 || echo 有缺的)；/data 还空 $(df -BG --output=avail /data 2>/dev/null | tail -n 1 | tr -d ' ')"
EOF
```

```bash
bash -s <<'EOF'
B=/data/zxyan/paper/opd; ME=v10.43.2-20270104; AHEAD="v10.33-20261223 v10.20.1-20261227 v10.37-20270104 v10.42-20261227 v10.48-20261228 v10.49-20261228 v10.50-20261229 v10.24-20261223 v10.49.1-20261229 v10.50.1-20261229 v10.49.2-20261231"; BEHIND="v10.51.1-20261231 v10.54.1-20270101 v10.52.1-20270102 v10.32.2-20261230 v10.53-20270106 v10.38-20261228"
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

1. **认版本。**这份开工语只配 `v10.43.2-20270104.zip`，定稿 2026-12-29 07:44（研究者本机时间），`probe/probe.yaml` 的 sha256 前 12 位是 `3ae55a6c9dc0`。第二节解压以后代码块里会核一次；对不上，就是传上来的 zip 和这份文字不是同一次打的：停下，告诉研究者，不拿别的 zip 代替。
2. **等别的包跑完。**没有别的包在跑，直接做第 3 条。有，就等：每 10 分钟用 `sleep` 等一次，只用只读命令看下面三条；不解压、不装环境、不搬结果、不起任何程序，也不碰那个包的目录、窗口和进程。
   - ① 八张卡都空：`nvidia-smi` 里没有计算进程，每张卡已用显存不到 2 GiB。
   - ② 那个包的任务都收尾了：`python3 -I $S/orchd.py status --td <它的任务目录>`，“== 任务：”那一行里没有 running、reserved。任务目录在 `/data/zxyan/paper/opd/Transfer2byd-unpacked/` 下面，形如 `Transfer2byd-<包名>-unpacked/orch-<包名>`。守护进程（`orchd.py daemon`）、看板和窗口跑完也不会自己退，不算没跑完。
   - ③ 它的正式回传写完了：`/data/zxyan/paper/opd/Transfer2me/Transfer2me-V<版本号>/` 或它的 `md/` 里有 `RETURNED.json`（只有 `RETURNED-clock.json` 不算）。
   - 三条连着两次（隔 10 分钟）都满足就往下做。① 加上 ②、③ 里的任意一条已经满足满 1 小时，也不再等，照样往下做，第一次汇报里写清缺的是哪条、当时看到什么。只有 ① 满足、②③ 都缺，多半是那个包停在一道门上等人：把看到的原样告诉研究者一次，接着等；① 连着满 3 小时、②③ 还是都缺，就不再等，照样往下做，第一次汇报里写清。那个包留下的东西一件都不动。
3. **第一次汇报的第一行**写：包 `v10.43.2-20270104`，zip 的 sha256 前 8 位（第二节会算），指纹对上没有。研究者拿它和 `NEXT.md` 的表对一眼，就知道是不是最新版。

## 零、写死的云端路径（全部在 `probe/paths.json`，代码只读这张表）

| 用途 | 路径 |
|---|---|
| 实验包 zip | `/data/zxyan/paper/opd/raw-zip/v10.43.2-20270104.zip` |
| 解压目录（`U`） | `/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.43.2-20270104-unpacked/` |
| 包（`PKG`，zip 的根目录 `Transfer2byd/`） | `$U/Transfer2byd` |
| 任务目录（`TD`，放在解压目录里） | `$U/orch-v10.43.2-20270104` |
| 模型 / 数据 / 评测集 | `/data/zxyan/model/`、`/data/zxyan/DATA/`、`/data/zxyan/Benchmark/` |
| 环境根（`OPD_ENVS`）；本包用的环境 | `/data/zxyan/paper/envs`；`/data/zxyan/paper/envs/envs/es-20261202-1/{cuda-12.9,cuda-13.0,eval,slime,verl}` |
| 产物根（`RT`）；本包结果 | `/data/zxyan/opd-runtime`；`/data/zxyan/opd-runtime/results/probe-v10-43-2/` |
| 正式回传 | `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.43.2/`（`md/` 是要复制给研究者的分卷，`raw/` 是同一份内容的原始文件） |
| skill 要存的内容 | `/data/zxyan/paper/skill/v10.43.2-20270104/` |
| 中间产物（用完即删） | `/data/zxyan/paper/tmp/v10.43.2-20270104/`（`TMP-LOG.json` 记每项的建立与删除时间） |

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
> **新结果根**：本包用新的 `probe-v10-43-2` 与空的本次回传命名空间。本包不读任何旧结果根；它们可能已经搬去对象存储，不在 `/data` 上是正常的。任何旧结果根都不得手工删除或移动。

```bash
Z=/data/zxyan/paper/opd/raw-zip/v10.43.2-20270104.zip
U=/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.43.2-20270104-unpacked
sha256sum "$Z"; mkdir -p "$U" && python3 -m zipfile -e "$Z" "$U/"
PKG=$U/Transfer2byd
sha256sum "$PKG/probe/probe.yaml" | cut -c1-12      # 应为 3ae55a6c9dc0（这份开工语只配它）；不是就停下，告诉研究者
# 清掉旧包留下的覆盖变量（代码只读路径表；设了且与表不同，p0 会判不过）
unset STUDENT_HF V104_STUDENT_HF V104_TEACHER_HF TEACHER_HF_QWEN3_32B STUDENT_REF_LOAD V104_CKPT_OUT PROMPT_DATA \
      V104_PROMPT_DATA V104_FROZEN_DIR V10_EVAL_DIR PROBE_PATHS_FILE PROBE_PATHS_OFF V105_SMALL_SMOKE V104_SMALL_SMOKE \
      V109_EVAL_SMOKE_MAX_NEW OPD_CLOUD_USER_ROOT PROBE_ROOT PROBE_RET_DIR PROBE_TMP \
      OPD_POOL_COPY PROBE_FAKE PROBE_SYNTHETIC OPD_SYNTHETIC
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare            # 先只看计划：status 应为 ok、problems 为空；然后先做本代码块下面“换包时”那一条，再往下进场
# 第 0 步 进场（用时不计入任何实验计时；说明见 $PKG/probe/stage/README.md）：只把本包路径表点到的模型、数据、题集从 /mnt/icd-sys/ 下本账号目录拷回 /data/ 下原路径，核对通过才往下走
# 首次上云先照 $PKG/probe/stage/FIRST-TRIP.md 做一次性检查（只用专用试验名，不动正式输出），记下通过与否：没通过就不做第六节的出场
# 告警（unknown-key、absent-*、external-link-skipped）把摘要记一笔后继续；必需输入缺失、空间不足、慢速、疑似读到缓存、冲突才停，原样报给我；报结果根已有文件也停下报告，不自己加 --ack-existing-results
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.43.2-20270104; mkdir -p "$STAGE_RECEIPTS"   # 回执目录：在包解压目录旁、四个数据根之外；进场、出场同用这一个
python3 -I -B $PKG/probe/stage/stage.py plan-in     --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py probe-speed --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py in          --receipt-dir "$STAGE_RECEIPTS"   # 通过后（下两行 source 之后）用 probe_run.py note "stage-in …" 只记件数、字节、实测吞吐
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare --apply    # 建目录；~/skill、~/multiagent.md 挪进 paper/skill/v10.43.2-20270104/（旧位置留符号链接）
source /data/zxyan/paper/tmp/v10.43.2-20270104/paths.env               # export OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP
export ORCH_BIN=$S/orchd.py
# tmux 的全局环境里还留着上一个包的路径，新开的会话会带进去，p0 就判不过（v10.19.1 真出过）：起 orchd 之前换成本包的
for v in OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP; do eval "tmux set-environment -g $v \"\$$v\""; done; tmux set-environment -gu PROBE_ROOT
tmux show-environment -g | grep -E '^(PROBE_RET_DIR|PROBE_ROOT|PKG|TD)='     # 应只有三行，都指着本包；不是就停下看
```

- **换包时：把跑完的旧结果搬走**（研究者 2026-12-22 定：结果不在 `/data` 长留，正本放 `/mnt`，要用时再拉回来）。`/data/zxyan/paper/opd/tools/store/README.md` 在，就照它“换包时”那一节做，没有别的包在跑才做，放在后台、至多 40 分钟。它不在、但 `/data/zxyan/paper/opd/raw-zip/store-tool-20261222.zip` 在：先核 sha256 是 `8b07efd1bc874efdd77dd1908fb81a0659105add68def7bac13f27e62dd9b26c`，对上就 `python3 -m zipfile -e <这个 zip> /data/zxyan/paper/opd/tools/`，照它“第一次用”那一节跑完自检再做；对不上或自检没过就跳过，在第一次汇报里说。两样都不在就跳过。做之前先看 `/data/zxyan/paper/opd/Transfer2me/` 下跑完的旧包：`md/` 里正式回传和补充卷都在、结果目录还在 `/data` 的，就在它的 `MOVE.txt` 末尾加一行那个结果目录名（写法如 `probe-v10-17`）；补充卷还没打的先不加，在第一次汇报里说一句。出错不耽误本包：记下最后 30 行，照常进场。除这个工具以外，不用任何别的办法删 `/data` 上的东西。
- `prepare` 报 `blocked` 时把输出原样报给我，不自己改路径。解压后先完整读一遍 `VERSION`（`v10.43.2 2027-01-04`）、`probe/README.md` 与 `probe/云端改代码指南.md`，不一致时先告诉我。`probe/README.md` 第 2 节列的任务链若与 `probe/probe.yaml` 不符，停下报告，不按旧表启动。`云端改代码指南.md` 是这一版新写的：小毛病你可以当场修，旧包那套自修复的办法本包不用。
- **tmux 会话**（`SES`）：`paper-v10-43-2`。

## 二之二、看机器、备齐教师权重（起 orchd 之前；不算进 9 小时）

**第一步：看这台机器放不放得下**（两三分钟；冷盘上装载库可能要十分钟）。

```bash
R=$RT/results/probe-v10-43-2; mkdir -p "$R/_probe"
/data/zxyan/paper/envs/bin/opd-env-run es-20261202-1/slime -- python3 -I -B $PKG/probe/scripts/exp/opd6/moe_look.py --out "$R/_probe/v1043-look.json"; echo "结论码 $?"
```

- 它量单进程锁页上限、主机内存（“可用”和“真空闲”两个数都印：装着文件的页算可用，不算真空闲；拦不拦只看可用的，真空闲的等训练格起引擎以前再问）、容器自己的内存上限、`/dev/shm` 的空余和里面已有的东西（235B 一份、`t1` 的 32B 三份、再留 16 GiB，共要 637 GiB）、两个内存节点，再在 0 号卡上起真尺寸的一层、试一次编译器。`/dev/shm` 里已有的，只有本包会原样接着用的那几份（本包自己的教师目录里、收据写着装完的）从 637 里减掉；别处的，同名也不减，按 `不抵扣` 开头的行报出是哪个文件夹、多大。只读只试，什么都不删。把它印出来的每一行原样写进第一次汇报。
  - `0`：够，往下走第二步。
  - `7`：锁页上限、主机内存、容器的内存上限或 `/dev/shm` 不够。**停在这里，不下载、不起 orchd**，把那几行原样报给我。`/dev/shm` 里躺着别的包留下的大件时，写清是哪个文件夹、多大；谁的都不删，等我回话。
  - `8`：那一层或编译器报错。先原样再跑一次；还是 `8`，停在这里，报首个报错。

**第二步：备齐教师权重**（470 GB。前一个包可能已经在后台下好了：都在、都对时，只花整个读一遍的时间，约 5 到 65 分钟，看存储；要从头下，看外网约 40 分钟到 2 个半小时）。

```bash
M=/mnt/icd-sys/zxyan/model/Qwen3-235B-A22B; W=/data/zxyan/paper/tmp/fetch235; mkdir -p "$W"
FT=(/data/zxyan/paper/envs/envs/es-20261202-1/slime/bin/python -I -B "$PKG/probe/scripts/cloud/fetch235/fetch235.py" --dest "$M" --work "$W" --idle-cards)
set +m      # in an interactive shell the job control would give the download another process number than the one watched below
LOG="$W/log"; MAX_S=${FETCH_WAIT_MAX_S:-36000}; POLL_S=${FETCH_POLL_S:-600}; MAX_RESTARTS=${FETCH_MAX_RESTARTS:-3}
START_TS=$(date +%s); restarts=0; EXTRA=(--verify)
alive() { local s; [ -r "/proc/$1/stat" ] || return 1; s=$(sed 's/.*) //' "/proc/$1/stat" 2>/dev/null | cut -d' ' -f1); [ -n "$s" ] && [ "$s" != Z ] && [ "$s" != X ]; }
start_fetch() {
  RUN_ID="$(date +%Y%m%d-%H%M%S)-$$-$RANDOM-$restarts"; RC="$W/rc.$RUN_ID"
  setsid nohup bash -c 'rc=0; log=$1; out=$2; shift 2; "$@" >> "$log" 2>&1 || rc=$?; printf "%s
" "$rc" > "$out.tmp" && mv "$out.tmp" "$out"' _ "$LOG" "$RC" "${FT[@]}" "${EXTRA[@]}" > /dev/null 2>&1 < /dev/null &
  WRAP_PID=$!; echo "started fetch run=$RUN_ID pid=$WRAP_PID rc=$RC args=${EXTRA[*]:-none}"
}
start_fetch
while :; do
  if [ -s "$RC" ]; then
    code=$(cat "$RC"); echo "fetch done rc=$code run=$RUN_ID"; tail -5 "$LOG" 2>/dev/null || true; break
  fi
  if ! alive "$WRAP_PID"; then
    wait "$WRAP_PID" 2>/dev/null || true
    if [ -s "$RC" ]; then
      code=$(cat "$RC"); echo "fetch done rc=$code run=$RUN_ID"; tail -5 "$LOG" 2>/dev/null || true; break
    fi
    if [ "$restarts" -ge "$MAX_RESTARTS" ]; then
      echo "STOP: fetch process $WRAP_PID exited without $RC after $MAX_RESTARTS restarts; report to researcher"; tail -5 "$LOG" 2>/dev/null || true; code=99; break
    fi
    restarts=$((restarts + 1))
    if grep -q "of 128 files are right" "$LOG" 2>/dev/null; then EXTRA=(); else EXTRA=(--verify); fi
    echo "fetch process $WRAP_PID exited without $RC; restarting ($restarts/$MAX_RESTARTS) with args=${EXTRA[*]:-none}"
    start_fetch; continue
  fi
  elapsed=$(( $(date +%s) - START_TS ))
  if [ "$elapsed" -ge "$MAX_S" ]; then
    echo "STOP: fetch waited ${elapsed}s (limit ${MAX_S}s), still no $RC (pid=$WRAP_PID run=$RUN_ID restarts=$restarts); report to researcher"; tail -5 "$LOG" 2>/dev/null || true; code=124; break
  fi
  tail -3 "$LOG" 2>/dev/null || true
  left=$(( MAX_S - elapsed )); nap=$POLL_S; [ "$left" -lt "$nap" ] && nap=$left
  [ "$nap" -gt 0 ] && sleep "$nap"
done
echo "fetch_wait_exit=$code"
```

- 仓库 `Qwen/Qwen3-235B-A22B`，只认提交 `8efa61729e24bd65b1d152b5ab5409052aa80e65`，128 个文件、470,211,119,274 字节，清单在程序旁边（`fetch235/files.tsv`）。程序先把 128 个文件的指纹全部核一遍，只下缺的和不对的；逐个下到 `$W`，核过再整个拷进模型目录，本地那份随手删。前一个包起的那一个还没退，它自己等到那一个结束再核。
- 上面这一段每次起动都用自己的 `rc` 文件名（`$W/rc.<时间>-<pid>-<随机数>-<次序>`），不会把上一次晚写的 `rc` 当成这一次的；每 10 分钟看一次 `tail -3 "$W/log"`；进程没了又没有本次的 `rc` 就打印一句、照“再起”那条规则重起，至多三次；从起动算起满 10 小时还没好，就打印现状、停下报给我。`$RC` 出现就是结束，日志最后一行是结论：
  - `ALL THERE`（代码 `0`）：128 个都在、都对，往下走第三节。它前面那一行写着权重文件还有多少留在内存里，抄进第一次汇报；留着的多也不停，训练格起引擎以前会再放一次。
  - `PARTLY n of 128`（`7`）：有几个没下来，日志里有名字和首个报错。再起一次（写法见下面“再起”）；第二次还这样就停下，把那几行报给我，网络不用你查。云端平时用别的办法下模型的，就用那一种下剩下的，提交号和指纹不能变，下完照“再起”核一遍，要 `ALL THERE`。
  - `STOP …`：停了，原因写在后面。`no room`（`3`）是放不下，写着空多少、要多少：查清是谁占的报给我，不删别人的文件。`nothing comes through`（`9`）是一个都下不来：再起一次，还这样就停下报给我。`the cards were busy`（`8`）是显卡被别人占满 6 小时：报给我一次，再起一次接着等。
  - 要停它：`grep -qa fetch235.py "/proc/$(cat "$W/pid")/cmdline" && kill "$(cat "$W/pid")"`。
  - **再起**：日志里已经有 `… of 128 files are right` 那一行的，还是上面那一段，把 `EXTRA=(--verify)` 改成 `EXTRA=()`：核过的不重读，从断处接着下。还没有那一行的（核到一半停的），原样再起。
- **当场补**（只在开工以后 `t235-files` 点名时用；开工以前用不着）。它读那一格写下的收据，只重下点到名的那几个：缺的、截断的、后来被改过的、大小和时间都没变而内容不对的，都补得了；别的一个都不读，也不等显卡：
  ```bash
  source /data/zxyan/paper/tmp/v10.43.2-20270104/paths.env; M=/mnt/icd-sys/zxyan/model/Qwen3-235B-A22B; W=/data/zxyan/paper/tmp/fetch235; mkdir -p "$W"
  FT=(/data/zxyan/paper/envs/envs/es-20261202-1/slime/bin/python -I -B "$PKG/probe/scripts/cloud/fetch235/fetch235.py" --dest "$M" --work "$W" --receipt "$RT/results/probe-v10-43-2/_probe/v1043-files.json")
  set +m      # in an interactive shell the job control would give the download another process number than the one watched below
  LOG="$W/log"; MAX_S=${FETCH_WAIT_MAX_S:-36000}; POLL_S=${FETCH_POLL_S:-600}; MAX_RESTARTS=${FETCH_MAX_RESTARTS:-3}
  START_TS=$(date +%s); restarts=0; EXTRA=()
  alive() { local s; [ -r "/proc/$1/stat" ] || return 1; s=$(sed 's/.*) //' "/proc/$1/stat" 2>/dev/null | cut -d' ' -f1); [ -n "$s" ] && [ "$s" != Z ] && [ "$s" != X ]; }
  start_fetch() {
    RUN_ID="$(date +%Y%m%d-%H%M%S)-$$-$RANDOM-$restarts"; RC="$W/rc.$RUN_ID"
    setsid nohup bash -c 'rc=0; log=$1; out=$2; shift 2; "$@" >> "$log" 2>&1 || rc=$?; printf "%s
" "$rc" > "$out.tmp" && mv "$out.tmp" "$out"' _ "$LOG" "$RC" "${FT[@]}" "${EXTRA[@]}" > /dev/null 2>&1 < /dev/null &
    WRAP_PID=$!; echo "started fetch run=$RUN_ID pid=$WRAP_PID rc=$RC"
  }
  start_fetch
  while :; do
    if [ -s "$RC" ]; then
      code=$(cat "$RC"); echo "fetch done rc=$code run=$RUN_ID"; tail -5 "$LOG" 2>/dev/null || true; break
    fi
    if ! alive "$WRAP_PID"; then
      wait "$WRAP_PID" 2>/dev/null || true
      if [ -s "$RC" ]; then
        code=$(cat "$RC"); echo "fetch done rc=$code run=$RUN_ID"; tail -5 "$LOG" 2>/dev/null || true; break
      fi
      if [ "$restarts" -ge "$MAX_RESTARTS" ]; then
        echo "STOP: fetch process $WRAP_PID exited without $RC after $MAX_RESTARTS restarts; report to researcher"; tail -5 "$LOG" 2>/dev/null || true; code=99; break
      fi
      restarts=$((restarts + 1))
      echo "fetch process $WRAP_PID exited without $RC; restarting ($restarts/$MAX_RESTARTS)"
      start_fetch; continue
    fi
    elapsed=$(( $(date +%s) - START_TS ))
    if [ "$elapsed" -ge "$MAX_S" ]; then
      echo "STOP: fetch waited ${elapsed}s (limit ${MAX_S}s), still no $RC (pid=$WRAP_PID run=$RUN_ID restarts=$restarts); report to researcher"; tail -5 "$LOG" 2>/dev/null || true; code=124; break
    fi
    tail -3 "$LOG" 2>/dev/null || true
    left=$(( MAX_S - elapsed )); nap=$POLL_S; [ "$left" -lt "$nap" ] && nap=$left
    [ "$nap" -gt 0 ] && sleep "$nap"
  done
  echo "fetch_wait_exit=$code"
  ```
  看法、结论行和代码同上；`PARTLY` 时这一段原样再起，补好的不重下。
- 权重不进 `/data/zxyan/model/`，不写进路径表，进场那几条 `stage.py` 也不管它；跑完也不清。开工以后 `t235-pack` 还会把 128 个文件整个再核一遍，核对无误那一刻起才开始算十二格的六小时。

## 三、起 orchd、任务顺序、自修复与 9 小时墙钟时限

- 照骨架第二节跑 `orchd.py init --td $TD --manifest $PKG/state/manifest.json --pkg $PKG --runtime $RT …`，`init` 后立刻登记 `mainguard`：
  ```bash
  NONCE=MG-$(date +%s)-$RANDOM; echo "主窗登记暗号 $NONCE"
  python3 -I $S/mainguard.py register --td $TD --nonce $NONCE --prompt $PKG/probe/主窗开工语.md
  python3 -I $S/mainguard.py status --td $TD
  ```
- **本包问三件事：真的 235B 教师能不能在一台八卡机上只用一份锁页的主机副本，给每次更新的 240 条回答逐词打分；和 32B 教师比，一次更新慢多少；只用两张卡能不能走完整次更新**。没有对手，不设胜负线，不判质量。教师 437.9 GiB，单张卡放不下，在 `/dev/shm` 里放一份（一个文件），八个打分进程各自锁页，逐层搬进自己的卡，每次更新每张卡恰好走一遍。学生 Qwen3-4B，每次更新 30 题 × 8 答 = 240 条，回答上限 8192、思考模式、温度 1；每个训练格 2 次预热、6 次计分。两张卡那一格每次更新 8 题 64 条，换四张卡时 15 题 120 条。细则在 `probe/README.md` 第 1、2 节。
  - 任务链：P-BASE / P-STORE → P-ISO（iso、p0）→ GISO → P-BOOT（t1）→ GBOOT → P-TIME（十二格）→ P-RT（RF）→ P-CLEAN；P-CLOCK 是时钟档，只交已有材料。两道门无默认放行。没有 P-SCORE，判词都在本机出。
  - 十二格：`t235-pack`（核 128 个文件，装成一份主机副本，全部回读）、`t235-o`（我们自己的打分，一张卡，当场核预取开关逐位相等）、`t235-h`（库自己打同一批分，可缺）、`t235-r`（SGLang 八卡服务原始权重，给同一批 32 条打分）、`t235-y`（训练，第一块的 235B 那一格）、`t32-b1`（同一套程序换 32B 教师，同题同序）、`t235-2`（只用 0、1 号卡训练）、第二块 `t32-b2`、`t235-b2`，第三块 `t235-b3`、`t32-b3`，`t235-n`（教师池单独跑，只描述，可缺）。**库和我们逐位相同时，程序自己把 `t235-r` 挪到最后**，这时它只是一份记录，可以缺；看到次序跟 `probe.yaml` 里写的不一样，不是出错。一格靠一格：前一格没成，靠它的格不起、不留记录，P-TIME 的输出里印着原因（`waits: no_pack` 这样的一行）。`t235-y` 没过三道门，后面的训练格都不开（`first_pair_open`）；一块里前一格没成，后一格不开（`pair_lost`）；六小时里放不下一整块、或要给 `t235-2` 留着时间，就不开（`no_room`），先丢第三块，再丢第二块。这三种都不是故障，不修、不补。
  - **P-TIME 一结束，回传马上打出，主机副本跟着清掉**：事后再起一次 P-TIME 接不上。所以能等的都在格子里面等（下面几条），该修的在求助单等你的那 15 分钟里修。机器重启或编排器被杀以后由 orchd 自己接着跑，做完的不重做。
  - **`t1` 一定要成**：十二格都要读它最后写出的登记（`_probe/v1043-science-registration.json`），由代码写，不手写、不改。`t1` 没过会点名、写求助单、等一次小修，修没修都再起一次；该给的几趟都用完还没过（没有小修时就是连败两次），主窗当场把 `GBOOT` 判成失败：写 `$RT/results/probe-v10-43-2/_probe/gate-decide-GBOOT.json`，内容 `{"verdict":"fail","why":"t1 连败两次：<首个报错>"}`，并记 `difficult.py new`；不写，门会一直 `hold` 到第 9 小时。之后十二格都不起，直接回传。
  - **文件不全或不对**：`t235-pack` 不退，在原地等，最多一小时，每五分钟看一次；心跳里 `t235-files` 那一条点名是哪几个，同时有一条 orchd 报警。当场照第二之二节“当场补”那三行起一次（不是第二步那三行：那三行先把 470 GB 全读一遍，存储慢时赶不上这一小时），补好以后它自己接着核、接着装，核对过的不重读。读错一次的它自己先重读，读对了就不点名。一小时还不对就记 `files_not_right`，往下是回传。装包中途被杀、或到了 120 分钟，它自己再起一次，从写到的那一层接着写；回读对不上的那一层，它自己重写一次。
  - **主机内存**：235B 那一份 437.9 GiB，加上 32B 的三份约 183 GiB，都在 `/dev/shm`（这台机器上限约 1,008 GiB）。放不下时装包程序写明有多少、要多少（代码 3），这一格记失败。遇到这一条，查清是谁占着 `/dev/shm`，原样报给我；不杀别人的进程，不删别人的文件。
  - **训练格起引擎以前，先等主机内存真空出来**：每个训练格自己让内核放掉 128 个权重文件的页，再看两个内存节点真空闲的够不够（八张卡合计 349 GiB，四张 231，两张 173；每个节点也单看：235B 的格按卡分摊，八张卡时每个节点至少 174.5 GiB，两张卡的那一格只看 0、1 号卡所在的节点；读不到卡在哪个节点就只看合计，原因写进这一格记录的 `node_line_skipped`）。不够就在原地每十秒再问一次，`t235-y` 最多等 30 分钟，别的 10 分钟，够了自己起。等满一分钟，心跳和 orchd 报警里会有一条 `v1043-host-memory`，头一句是“主机内存不够，差 N GiB，别的任务一放手就会自己接着跑，不用重贴”。你只做两件事：看清是谁占着（`ps aux --sort=-rss | head`、`ls -l /dev/shm`，只看不动），连同那条报警原样报给我。想自己再问一遍：`python3 -I -B $PKG/probe/scripts/exp/opd6/host_free.py now --cards 8`（退出码 0 是够，3 是不够）。不杀别人的进程，不删别人的文件，不停格，不重派，不开小修。等满还不够，那一格记 `no_host_memory`，引擎不起：`t235-y` 这样收场，后面的训练格都不开（`first_pair_open`），不吃这份内存的 `t235-n`、`t235-r` 照跑，回传照常打出；后面的配对格只丢那一对，`t235-2` 只丢它自己。
  - **打分关不过就不训练**（`_probe/v1043-score-gate.json` 的 `y_may_start` 是 `false`）：线在数据到之前就定了，全在 `moe_lines.json`。停在这里是结果，不是故障，不许放宽，也不用小修，照常回传。
  - **训练**先用 `stream`；`t235-y` 里学生写回答或训练时某张卡显存不够，代码自己换 `stream-swap` 再起一次，只此一次，两次都不够就是结果，后面的 235B 格也跟着用它；教师打分时不够不再起，直接是结果。后面的配对格显存不够不再起，那一对作废。**`t235-2` 只用 0、1 号卡，另外六张空着是对的**，不往上放东西；它两张卡显存不够（哪一段都算）时，代码自己换 0 到 3 号卡、120 条再起一次，没有第三次，两次都不够也是结果。有一张卡锁不住整份副本（`not_page_locked`）时教师池不起，记录里写着哪张卡、第几层、错误码。连着两次更新都超过 600 秒就停（`too_slow`），也是结果。每个训练格跑完了还要过三道门（用到的卡都锁住整份副本、每次更新每张卡恰好走一遍、六次更新都打完分）：红的记 `gates_failed`，读不出的记 `gates_unread`，都不修、不重跑，原始记录会带回本机判。每次更新里两个内存节点真空闲的最低值也记着，跟回传带回，不用你看。
  - 格表、时限、覆盖文件主窗一律不改。
  - **复用既有产物**：新栈起点 `c0`（`/data/zxyan/model/Qwen3-4B-torch_dist-es20261202-1`）与冻结批（`/data/zxyan/opd-runtime/frozen/v10.4/`）由 `P-ISO/p0` 核对哈希与路径表，缺件报错不自建。
- **门 `hold` 与当场小修（严格照 `probe/云端改代码指南.md`；只经 `probe/scripts/common/cloudfix.py` 这一条路）**：
  1. 门不设默认值；遇到状态码 `-1`（崩溃、卡死、启动即退、等资源超 120s、交接缺件、关口中止、题文件核对失败）时，判门任务原地每 60 秒轮询 `hold`（写 `_probe/hold-<门>.json`，不退出）。状态码 `0`（必须带证据）是有效定局，**绝不许修**。
  2. 格子、门前的步骤、计分或回传因执行故障失败、又是小毛病的，你不需等我，当场修。**每次心跳看一眼 `$RT/results/probe-v10-43-2/_probe/cloudfix/` 里有没有新的 `REQUEST-*.json`**（同时会有一条 orchd 报警）：调度件正停在那一格等你，**15 分钟内**没人认领就照原来的规则往下走。认领用 `cloudfix.py begin`，在它给的副本里改，填完 `FIX.md` 再 `apply`；换进去以后它自己重跑这一格。`P-RT` 正在打包时不要 `apply`，等它打完；真换了就重打一次。不打算修就马上 `decline`，省下等待。每条命令的写法和一个完整的例子在指南第 2、3 节，限额由工具自己数。orchd 自动开的修复窗也照这一套，同时只许开一条。
  3. 会改变被计时的程序、跑什么跑多少跟谁比、或者判据和算式的，一律不修：`decline` 并写清病因和你认为对的值，留给下一版。门还在 `hold` 的写 `_probe/gate-decide-<门>.json`（`{"verdict":"fail","why":"..."}`），并记 `difficult.py new`。只有 `P-BASE` 不过、`P-ISO` 过不去或哈希锁不一致时才整包停下等我。
  4. **包里的文件只经 `cloudfix.py` 改**，格表、时限、清单和名单外的文件一律不动。没登记的改动会让下一格停队；不要自行重录防改锁来代替证据。改了什么由回传自动带回，供本机逐件复核；你再记一行修过哪几条：`python3 -I -B $PKG/probe/scripts/common/probe_run.py note "一句话"`。
  5. **串行账本**：同一结果根里换代码只有登记过的小修这一条路；不手改账本、不混格、不借旧票，不能用替身补证。
- **v10.43.2 的计时、余时与失败说明卡（`probe/README.md` 第 1、2 节，先读）**：
  1. **外来负载由代码按格处理，你和研究者都不用操作**：只有开工（`iso`）和 `t1` 各量一次 600 s 外载，量完就开工，不等；十二格起跑前不量也不等，外载在计时窗口里量，跟着读数一起回传，高不高都不作废，判词由本机算。**本包不设全局放行：不要写 `allow-loaded` 或任何放行文件**，机器受载也照登记跑。`GISO` 若 `hold`，把 `preflight.json` 的 `blocking_findings` 原样报给我。
  2. **起跑核验**：`GBOOT` 核共用环境与锁页让出的拷贝路由。开工前的格解释器信号后端自检见第二节开头，不过就停、不起格。
  3. **时间**（推算，低 / 中 / 高）：常规开工约 0.9 h，十二格共 3.3 / 4.5 h，慢的时候第三块不开，约 6 h；训练换放置、或 `t235-2` 换四张卡再起一次，多 0.4 / 0.5 / 1.2 h。存储留不住权重时 `t235-r` 自己冷读，要三个多小时，这时后两块多半不开。十二格另有一口六小时的钟，从文件核对无误起算；第 9 小时停开新格并由 P-CLOCK 交已有材料。每格上限 `t235-pack` 120 分钟、`t235-o` 45 分钟、`t235-h` 60 分钟、`t235-r` 250 分钟、235B 教师的训练格 110 分钟、32B 教师的训练格 60 分钟、`t235-2` 110 分钟、`t235-n` 25 分钟，都是防卡死用的，不是计划。没跑记未跑、不回补、不填 0。自己会再起一次的只有上面写明的四种（装包、`t235-y` 换放置、`t235-2` 换四张卡、`t1`），别的失败只有经 `cloudfix.py` 登记过一次小修才再起一次。看到因此多出来的一趟，不是故障：每一趟有自己的目录，判分只认通过的那一趟。
  4. **显卡会空着很久，不是卡死**：`t235-pack` 全程不用显卡（核文件、装包、回读，合计可到两个小时）；`t235-o` 先锁页 1 到 15 分钟；`t235-h` 和 `t235-r` 装载 470 GB 权重各要几分钟到几十分钟；235B 教师的训练格和 `t235-n` 起跑后每张卡一个进程一起锁页，几分钟，最慢可到 38 分钟；`t235-r` 排在最后时，先花 5 到 15 分钟把 128 个文件重读进内存（训练格放掉了它们），要还剩 60 分钟以上才起。不提前判它卡死，也不手动停。机器刚开、32B 权重从盘上冷读时，`t1` 的头一条臂可能到 1,500 s 还没起来，代码会再起一次：看到它不要停包。
  5. **`/data/zxyan/opd-runtime/frozen/v10.4`（2.8 GB）要在 `/data` 上**，缺了 `P-ISO/p0` 不过，整包停在 `GISO`：从 `/mnt/icd-sys/zxyan/` 下原样拉回，再照下面“外来进程铁律”里写的改名重派。
  6. **失败说明卡与代理说明入口**：每个状态不是 `1` 的格、没放行的门、被跳过的任务，代码当场写失败说明卡。**打 `RF` 之前**用 `failure_cards.py list / show / note` 给每张卡补写具体原因与依据（拿不准就写“没能核实”，不要猜）。主窗如需另写排查笔记，只许用 `python3 -I -B $PKG/probe/scripts/common/probe_return.py agent-note add <文件> --title "<标题>"`（合计上限 6 万字，自动脱敏并入 `agent-notes.md`）；补充数据目录只许用 `probe_return.py supp --in <目录> --tag <标签>`，**严禁手工打包 docx/tar**。
- **外来进程铁律（绝不自己杀进程）**：
  - **主窗与任何子窗绝不执行 `kill`、`pkill` 或全局 `ray stop` 关非本包进程**。
  - `P-ISO/iso` 只自己核外来 GPU 进程、NUMA 与交换区，再量一次 600 s 外载，不等；它**不再停表等人**。`GISO` 只会因为别人的显卡进程、NUMA、交换区或缺件停住，不会因为外载停住。`iso` 记 0 时 `GISO` 会 `hold`：把 `preflight.json` 的 `blocking_findings` 和等待记录 `_probe/v1014-wait-iso-*.json` 原样报给我。`P-ISO/p0` 报 `NEED-ENV.md` 时同样原样报给我。**占用清掉、缺件补齐以后你自己接着跑，不用等我**：先把 `$RT/results/probe-v10-43-2/P-ISO/iso/r1.final.json` 改名为 `r1.final.old.json`（没过的是 `p0` 就改 `P-ISO/p0/` 下同名的那一件，两格都没过就两件都改），再 `python3 -I $S/orchd.py retry --td $TD P-ISO`；不改名直接 `retry`，程序会当它做完了跳过，`GISO` 就一直停着。`GISO` 每分钟自己重判，不用动它。
- **独占核与 9 小时绝对墙钟时限（等人不停表）**：
  - GPU 任务均已配好 `cpu_bind: gpu-numa, cpu_exclusive: true, cpu_count: 176`，不要改动。
  - 按 `probe/README.md` 的回传流程操作，任务与回传触发点见 `probe/probe.yaml`。

- **正式回传也交了，毛病后来修好了、要整个再来：从头再起一趟**（只在我说要再跑时做）。同一个结果目录不能再用：正式回传交过以后，编排器不再恢复任务。

  1. 等 `P-RT`、`P-CLEAN` 都到终态，`nvidia-smi` 上一个进程都没有，再关掉守护窗：`tmux kill-window -t paper-v10-43-2:orchd`。
  2. 三个目录改名，什么都不删：
     ```bash
     R=$RT/results/probe-v10-43-2; unset PROBE_RET_DIR n     # 窗口里可能还留着别的包的，先清掉
     eval "$(python3 -I -B $PKG/probe/scripts/common/cloud_paths.py env | grep '^export PROBE_RET_DIR=')"     # 从路径表重取
     # 三个目录都在、回传目录是这个包的，才动手；.r1 已经在就用 .r2，不许覆盖
     if [ "${PROBE_RET_DIR##*/}" = Transfer2me-V10.43.2 ] && [ -d "$PROBE_RET_DIR" ] && [ -d "$R" ] && [ -d "$TD" ]; then n=1; while [ -e "$R.r$n" ] || [ -e "$PROBE_RET_DIR.r$n" ] || [ -e "$TD.r$n" ]; do n=$((n+1)); done; mv "$R" "$R.r$n" && mv "$PROBE_RET_DIR" "$PROBE_RET_DIR.r$n" && mv "$TD" "$TD.r$n" && echo "三个旧目录都叫 .r$n"; else echo "什么都没动：路径表没读到，或三个目录不全（回传目录 $PROBE_RET_DIR）。查清以后从第一行重来"; fi
     # 用 cloudfix.py 改过包里文件的，把改动的账带上；没改过的，这一行什么也不做
     [ -z "${n:-}" ] || [ ! -d "$R.r$n/_probe/cloudfix" ] || { mkdir -p "$R/_probe" && cp -a "$R.r$n/_probe/cloudfix" "$R/_probe/"; }
     ```
  3. 从第二之二节做起（看机器、核权重），再 `orchd.py init`；第二节的解压、进场不重做。钟从头算，主机副本重新装。
  4. 前面的回传（`….r1`）留着，两次都交；第二次开头记一行：上一次停在哪里、为什么、修了什么。

## 四、存放与清理（`P-CLEAN` 排在正式回传之后，受最终锁保护）

- `P-STORE`（`P-ISO` 之前）按 `probe/storage-plan.json` 把需要的模型与训练数据归位到 `/data/zxyan/model/`、`/data/zxyan/DATA/`，旧回传与 `orch-*` 归位；`model/` 里点名旧模型核对指纹相符才移入待删区（`P-CLEAN` 前随时可用 `python3 -I -B $PKG/probe/scripts/cloud/layout.py restore --apply` 挪回）。
- `P-CLEAN` 排在 **`P-RT`（正式回传 `RF`）之后**，由最终锁把关：只有正式归档已完成、任务全部到终态、无 `_probe/hold-*.json`、无在修（`_probe/selfheal-active.json`）且无本包残留进程时才真删，否则只写计划退 `0`。**本包不存检查点、不晋升学生；v10.11 的两个终点目录、v10.13 的 `P-LONG-A`、`P-LONG-L` 整个结果目录（`$RT/results/probe-v10-13/` 下，含存盘、`steps-norm.jsonl`、`train-args.txt`）及其它旧结果根任何情况下都不许手工删、不许手工挪**；`P-CLEAN` 真删的只有两处：`/data/zxyan/paper/tmp/v10.43.2-20270104/o` 和 `/dev/shm/proctor`（32B 三份约 183 GiB，235B 那一份 437.9 GiB；下载的权重不清，留在对象存储里），记录在 `_probe/storage-purge.json`。普通回传没成时它拒绝清理，这两处原样留着，谁也不手工删；把 `df -h /dev/shm` 的结果写进最后一次汇报，下一包开工前要看。删留表不符时报告，不手工补删。清理运行期间不要同时执行回传或补充回传命令。你和子窗严禁手动删挪 `/data/zxyan` 下的任何东西；唯一的例外是研究者 12-22 要求的存储小工具（第六节），它自己核对、自己记账，旧结果根也只由它搬。

## 五、正式回传、心跳与问题记录

- **正式回传**：全部写到 `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.43.2/`。**本包不设分段回传**：正式回传 `RF` 由 `P-RT` 打出（合计不超过 1,000,000 字、至多 7 卷），`P-CLOCK` 在第 9 小时（32,400 s）强制归卷当时已有材料，不作正式验收；七检、读回后才记正式完成。`P-CLOCK` 打包时记录还在变，会隔 60 秒再打，至多 3 次；训练停下以后 `P-RT` 仍会再打一次普通回传，两份都交。**`t1` 该给的几趟都用完、仍没过时**，`P-RT` 自己改打强制回传，以退出码 3 结束，只有 `RETURNED-clock.json`：这是预期的结尾，把全部卷交给研究者，再 `python3 -I $S/orchd.py accept --td $TD P-RT`；不修、不重跑、不清理。清理之后另有一小份 `PURGE`（不超过 3 万字），也要交给我。若打包时报“超限”，代码会先把各卷原样存进 `retained-RF`（或 `retained-PURGE`）并指出最大的文件：把这条输出原样报给我，不要自己删字段重打。`RF`、`PURGE` 以及任何 `Rfix` 打出时，把文件名和字数告诉我。回传按 `probe/RETURN-REQUIREMENTS.md` 与 `probe/probe.yaml` 的触发点执行；不另开回传窗或验收窗。
- **回传格式照原来的**（研究者 12-29 定）：正式回传、补件（`supp-*`）、搬运记录都只交包自己打的 markdown 卷，就是 `md/` 里的 `.md`，分块、分多卷。不另存 docx、txt 或别的格式，不合并，不改名，不手工拼包；研究者自己从 `md/` 把每一卷取走。以前要是贴过一段“把回传卷另存成 docx”，作废。
- **回传要求写在包里**：回传清单是一张机器可读的表（必须交什么、来自哪里、怎样检查，`probe/RETURN-REQUIREMENTS.md`）。收尾时代码逐项自检，缺件在失败总览和 `MISSING.tsv` 里点名（每次都有三行全局缺件 transfer/entry、transfer/exit、operations/operator；都不是故障，不用查），照常回传，不要为补缺件改代码（回传程序自己崩了除外：那是小毛病，照第三节修，再把 `apply` 印出的命令敲一遍）。
- **`P-RT` 失败怎么办**：`P-RT` 一失败，`orchd` 当场报警、自动开修复窗，不用等第 9 小时。先看它的退出码和 `md/`：
  - **退出码 3，只有 `RETURNED-clock.json`**：`t1` 一次都没过，这是预期的结尾，照上一条做。
  - **别的非 0，日志写着缺哪一件**：这一次没打成，没有可搬的卷。补齐或修好以后 `python3 -I $S/orchd.py retry --td $TD P-RT`。到第 9 小时还没有正式回传，`P-CLOCK` 强制交一份（凭据 `RETURNED-clock.json`，只搬它的 `files` 列出的）。
  - **退出码 1，`md/` 里没有卷**：回传程序自己崩了。看 `P-RT` 日志最后一段，照第三节用 `cloudfix.py` 修一次。20 分钟修不好就不修了，跑 `python3 -I -B $PKG/probe/scripts/common/probe_return.py build --forced`，当天交给我，说一句“这份是 forced”。
- **5 分钟心跳与看板**：心跳每 5 分钟写 `$RT/results/probe-v10-43-2/_probe/heartbeat.json`（含门等待与计时进度的 `cell-<任务>-<格>` 已起状态；查当前在等什么，看这个文件、`_probe/hold-*.json` 和 `_probe/v1014-wait-*.json`）。看板 `python3 -I $PKG/scripts/dash.py collect --td $TD &` 与 `python3 -I $PKG/scripts/dash.py serve --port 30390 &`，起不来记一行 `note` 即可。
- **问题记录（六要素必带）**：遇到的每一个问题当场用 `python3 -I -B $PKG/probe/scripts/common/probe_run.py note --who <窗名> "位置=... | 现象=... | 首错原行=... | 处置=... | 结果=... | 建议=..."` 记一行；若 `notes.md` 超 30 行，`P-RT` 前浓缩重记在末尾。

## 六、出场（正式回传生成并核验、`P-CLEAN` 也做完之后；用时不计入任何实验计时）

- 前提：第二节第 0 步的首次上云检查（`probe/stage/FIRST-TRIP.md`）已通过；**没通过就不做出场**，结果留在 `/data/` 下原处，并在回传说明里写一句“首次上云检查未通过，结果未迁到对象存储，留在本地”。本账号还有别的实验在写 `/data/` 时也先不做。
- 只跑下面三条：`plan-out`、`out`（都带本轮结果目录的 `--only`；本包不晋升学生，没有模型目录要迁），最后 `clean-inputs` 只预览（本版工具不执行删除，`--yes` 会被拒绝；要腾空间把预览清单报给我）。**主窗不跑 `clean-outputs`**——它只由研究者在确认上传队列已空、过了最短等待之后手动跑（`probe/stage/README.md`）。
- `out` 退出码 3（本轮范围迁完但有未决件）：把未决清单写进回传说明，不重试；其他非 0：停，原样报给我。`out` 的回读只说明当时读得到，不证明对象已持久化，所以 `/data` 上那一份不当场删。
- **搬走本包的结果**（研究者 2026-12-22 定）：补充卷也打完、`out` 通过之后，看 `/data/zxyan/paper/opd/tools/store/README.md` 在不在。在：照它“跑完一个包以后”那一节做，只给本包的结果目录；它要求离 `out` 至少 30 分钟，搬之前两边重新逐件核对，有一件对不上就一件不删。下一个包已经等着开工就不等，由下一个主窗换包时搬。不在：结果留在原处，在回传说明里写一句“存储工具还没装，结果已拷到对象存储，`/data` 上那一份没删”。

```bash
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.43.2-20270104   # 与第 0 步同一个回执目录（U 见第二节）
REL=$(python3 -I -B -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); a=d["account_root"].rstrip("/"); print(d["dirs"]["results"][len(a)+1:])' $PKG/probe/paths.json)   # 本轮结果目录（相对账号根）
python3 -I -B $PKG/probe/stage/stage.py plan-out     --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py out          --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py clean-inputs --receipt-dir "$STAGE_RECEIPTS"   # 只预览
```
