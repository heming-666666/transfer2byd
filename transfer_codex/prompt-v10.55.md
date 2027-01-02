# 主窗开工语（探针包 v10.55；整段发给主窗）
<!-- 科研开工语生成：Dot内部独立编写席1，gpt-6.2-astra / ultra（复用）；外部0。 -->

> 用法：整段发给主窗。研究者只管第一节开头那张表里的路径；云端路径以 `probe/paths.json` 为准，不自行改写。第二至六节不在这里重复：照云端已装的 skill 通用骨架 `/data/zxyan/paper/skill/v10.55-20270105/multiagent.md`（开工第一步挪过去后的位置；旧位置 `/data/zxyan/multiagent.md` 留有符号链接）的第二至六节做。
>
> 这是本包唯一的主窗 Prompt。包里的 `skill/P-主窗调用.md`、`skill/P0-怎么开始.md` 只指向这一页（基座那两份写的是基座那一包，照发会去跑基座）。

请使用 multi-agent-orchestrator skill 执行以下任务。

- skill 路径：`/data/zxyan/.claude/skills/multi-agent-orchestrator/SKILL.md`（Claude Code 只在 `~/.claude/skills` 下找 skill，所以它留在原处；开工第一步把它的逐文件哈希存进 `/data/zxyan/paper/skill/v10.55-20270105/`）。**不升级、不降级**：版本必须正好是 `probe/base.json` 的 `skill_version`（`2.5.1`）。
- 优先级照 skill 的 R02：安全硬约束 > 包内 `probe/README.md`、`probe/云端改代码指南.md` 与 `state/manifest.json` > 本开工语 > skill 的其他默认做法。认为某条规则明显不合理时先照做，在汇报第一行写「需要你决定：……（已照规则继续）」。
- 路径前缀：`S=/data/zxyan/.claude/skills/multi-agent-orchestrator/scripts`。

> **排队次序（总控窗 2027-01-01 08:01 重排；和下面“开工以前”第 2 条、第二节开头“上一个包收了尾，才动手”不一样的地方，以这一段为准）**
>
> 研究者一次贴了几个包，让它们一个接一个跑：`v10.33-20261223`（已交回） → `v10.20.1-20261227` → `v10.37-20270104` → `v10.42-20261227` → `v10.48-20261228` → `v10.49-20261228` → `v10.50-20261229` → `v10.24-20261223` → `v10.49.1-20261229` → `v10.50.1-20261229` → `v10.49.2-20261231` → `v10.43.2-20270104` → `v10.51.1-20261231` → `v10.54.1-20270101` → `v10.52.1-20270102` → `v10.49.5-20270104` → `v10.32.3-20270102` → `v10.53.1-20270103` → `v10.55-20270105`（**你**） → `v10.25.2-20270105` → `v10.22-20270107`。`v10.33-20261223` 和 `v10.38-20261228` 早就跑完交回了，不用等它们。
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
see '这个包的 zip（没传，或者没传完）' paper/opd/raw-zip/v10.55-20270105.zip@8076315
see '底环境' paper/envs/envs/es-20261202-1/slime/bin/python
see '底环境里的判分那一份' paper/envs/envs/es-20261202-1/eval/bin/python
see '冻结批' opd-runtime/frozen/v10.4
see '学生的起点' model/Qwen3-4B-torch_dist-es20261202-1
echo "看完了：$([ $ok = 1 ] && echo 都在 || echo 有缺的)；/data 还空 $(df -BG --output=avail /data 2>/dev/null | tail -n 1 | tr -d ' ')"
EOF
```

```bash
bash -s <<'EOF'
B=/data/zxyan/paper/opd; ME=v10.55-20270105; AHEAD="v10.33-20261223 v10.20.1-20261227 v10.37-20270104 v10.42-20261227 v10.48-20261228 v10.49-20261228 v10.50-20261229 v10.24-20261223 v10.49.1-20261229 v10.50.1-20261229 v10.49.2-20261231 v10.43.2-20270104 v10.51.1-20261231 v10.54.1-20270101 v10.52.1-20270102 v10.49.5-20270104 v10.32.3-20270102 v10.53.1-20270103"; BEHIND="v10.25.2-20270105 v10.22-20270107 v10.38-20261228"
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

1. **认版本。**这份开工语只配 `v10.55-20270105.zip`，定稿 2026-12-31 03:16（研究者本机时间），`probe/probe.yaml` 的 sha256 前 12 位是 `0b1cc5be2eed`。第二节解压以后代码块里会核一次；对不上，就是传上来的 zip 和这份文字不是同一次打的：停下，告诉研究者，不拿别的 zip 代替。
2. **等别的包跑完。**没有别的包在跑，直接做第 3 条。有，就等：每 10 分钟用 `sleep` 等一次，只用只读命令看下面三条；不解压、不装环境、不搬结果、不起任何程序，也不碰那个包的目录、窗口和进程。
   - ① 八张卡都空：`nvidia-smi` 里没有计算进程，每张卡已用显存不到 2 GiB。
   - ② 那个包的任务都收尾了：`python3 -I $S/orchd.py status --td <它的任务目录>`，“== 任务：”那一行里没有 running、reserved。任务目录在 `/data/zxyan/paper/opd/Transfer2byd-unpacked/` 下面，形如 `Transfer2byd-<包名>-unpacked/orch-<包名>`。守护进程（`orchd.py daemon`）、看板和窗口跑完也不会自己退，不算没跑完。
   - ③ 它的正式回传写完了：`/data/zxyan/paper/opd/Transfer2me/Transfer2me-V<版本号>/` 或它的 `md/` 里有 `RETURNED.json`（只有 `RETURNED-clock.json` 不算）。
   - 三条连着两次（隔 10 分钟）都满足就往下做。① 加上 ②、③ 里的任意一条已经满足满 1 小时，也不再等，照样往下做，第一次汇报里写清缺的是哪条、当时看到什么。只有 ① 满足、②③ 都缺，多半是那个包停在一道门上等人：把看到的原样告诉研究者一次，接着等；① 连着满 3 小时、②③ 还是都缺，就不再等，照样往下做，第一次汇报里写清。那个包留下的东西一件都不动。
3. **第一次汇报的第一行**写：包 `v10.55-20270105`，zip 的 sha256 前 8 位（第二节会算），指纹对上没有。研究者拿它和 `NEXT.md` 的表对一眼，就知道是不是最新版。

## 更正（总控窗 01-01 17:09 加）：几处说明写错了；和后面的原文、包里的页不一样的，以这里为准

这几条只改说明，代码不用动。

1. **五个环境一个都不能少，`verl` 也要在。**`docs/STATUS-BRIEF.md` 写“不用 verl 的环境”，说的是四臂都不拿 verl 训练；`P-ISO` 照样要把第一节那五个环境全部核过，少一个 `GISO` 就不放行。照第一节核，不省、不删。
2. **卡上有别人的进程。**起跑以前就在的，程序自己拦着不起，照第三节的办法等。跑到一半才来、收尾那一刻还在的，程序原样记下，算不算由本机定：不手工废格，不重跑，不改账。`probe/LOAD-REGISTRATION.md` 里“那一格不算”那一句作废。
3. **`up-pack` 和名字以 `len-` 开头的格 修好以后真要重派的，是 `P-TIME`，不是 `P-EDGE`。**这些格记在 `P-EDGE` 名下，起它们的是 `P-TIME`；`P-EDGE` 只对账，单独重派一格也不会起。`probe/云端改代码指南.md` 里“占卡的任务……用 `orchd.py retry <任务>`”那一行没写清这一点。
4. **次序停住不动**：`P-TIME` 一派就退，日志里写 `serial visit lacks native terminal`，卡上没有一格在跑。多半是派发器断在一格中间，那一格又不能再起了（起满了两次，或者剩下的时间不够）。先照修复指南修，至多 20 分钟。修不好就不等第 17 小时：看清卡上没有格在跑、也没有任务在等着自动重起，跑 `python3 -I -B $PKG/probe/scripts/common/probe_return.py build --forced`，再看回传目录里多了什么（不看退出码）：
   - 有 `RETURNED-clock.json`：把它列的那几卷当天交给我，说一句“这份是 forced”。交了这一份，这一趟就不再修、不再起格；
   - 没有它，`md/` 里有名字带 `incomplete` 的新卷：同一批号的几卷全交给我，说一句“这份是诊断”；
   - 两样都没有：把它印的话原样告诉我。

   后两种，第 17 小时程序自己还会再交一次。不补写记录，不挪旧的尝试，也不反复重派后面的任务。
5. **要“从头再起一趟”，先认准目录。**照第三节末尾那一段改名以前，把第二节代码块里 `source …/paths.env` 那一行再跑一次：它没报错，而且 `echo $TD` 的末尾是 `orch-v10.55-20270105`，才往下做；不然就停下，一个目录都别动。
6. **`P-CLEAN` 跑完以后还有一小卷 PURGE**（回传目录里 `STAGE-PURGE.json` 列的那几件，合计不超过 3 万字），和正式回传一起交给我；没有这个文件就说一句没有。

## 零、写死的云端路径（全部在 `probe/paths.json`，代码只读这张表）

| 用途 | 路径 |
|---|---|
| 实验包 zip | `/data/zxyan/paper/opd/raw-zip/v10.55-20270105.zip` |
| 解压目录（`U`） | `/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.55-20270105-unpacked/` |
| 包（`PKG`，zip 的根目录 `Transfer2byd/`） | `$U/Transfer2byd` |
| 任务目录（`TD`，放在解压目录里） | `$U/orch-v10.55-20270105` |
| 模型 / 数据 / 评测集 | `/data/zxyan/model/`、`/data/zxyan/DATA/`、`/data/zxyan/Benchmark/` |
| 环境根（`OPD_ENVS`）；底环境五件（全核，实际用前四件） | `/data/zxyan/paper/envs`；`/data/zxyan/paper/envs/envs/es-20261202-1/{cuda-12.9,cuda-13.0,eval,slime,verl}` |
| 产物根（`RT`）；本包结果 | `/data/zxyan/opd-runtime`；`/data/zxyan/opd-runtime/results/probe-v10-55/` |
| 正式回传 | `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.55/`（`md/` 是要复制给研究者的分卷，`raw/` 是同一份内容的原始文件） |
| skill 要存的内容 | `/data/zxyan/paper/skill/v10.55-20270105/` |
| 中间产物（用完即删） | `/data/zxyan/paper/tmp/v10.55-20270105/`（`TMP-LOG.json` 记每项的建立与删除时间） |

**Python 分工**：主窗、orchd 以及钉在 `c00` 的平台任务（`P-BASE`、`P-STORE`、`P-RT`、`P-CLEAN` 等，以 `state/manifest.json` 为准）用系统 `python3`（3.10）；实验格由 orchd 用 `/data/zxyan/paper/envs/envs/es-20261202-1/eval/bin/python`（3.12.7）起；训练与生成经 `opd-env-run es-20261202-1/slime`。不要自己换解释器。

## 一、环境包（必核，规范 16 第 4.4 节第 9 条）

本实验包与环境包分开。**研究者只给路径，安装由你（主窗）做**，都在起 orchd 之前做完；有格在跑时一律不装。研究者没改下表就用默认值：

| 环境包 | 默认路径 | 核对 |
|---|---|---|
| `Environment`（本包要用） | `/data/zxyan/paper/opd/raw-zip/Environment.zip` | sha256 见下面“标识”第一条 |

本包自己的代码不搭环境，只核对。五个环境都要验证为 `OK`。实际用 cuda-12.9、cuda-13.0、eval（格解释器）、slime（训练、写回答）；`verl` 只验，本包不用。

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
   选项与说明见解压出来的 `Environment/README.md`。装完把第 1 条再核一遍。下面几种情形停下，连同首个报错告诉我：zip 不在上表的路径（请我给路径）、sha256 不符、装完第二次核对仍不过。**已经装着、但指纹（`manifest_sha256` 或规格哈希）与上面写的不同：绝不覆盖、不重装，停下报告。**五环境都按原钉核；本包只走 slime，格解释器与启动层仍照原登记。不单独补装、不换解释器。
3. 环境里的 uv 和共用解释器一并核对是否齐全；除上表的环境包以外，不往系统或用户路径安装别的工具。
4. **没有要下载的**：这一包不用草稿模型，不要去下。模型、数据和题集都在路径表里，由第二节第 0 步拷进来。
5. **第一次汇报**一行：底环境写“已有”“装好”或“没成：首个报错”。

## 二、开工第一步：解压、核路径、整理 skill（起 orchd 之前，主窗里做）

> **信号后端自检（先读）**：本包的底子是已封的重出包 `v10.14.1-20261217`（pidfd 信号后端修复）。开工前自检：从已核路径表的 `python.cell` 取得格解释器绝对路径记为 `PYCELL`，在包根跑 `"$PYCELL" -I -B probe/tests/test_v14_pidfd_reissue.py --case supervisor`，应打印 `PASS v14 pidfd reissue supervisor` 并退出 `0`；不是就停下回报，不起格。
> **新结果根**：本包用新的 `probe-v10-55` 与空的本次回传命名空间。本包不读任何旧结果根；它们可能已经搬去对象存储，不在 `/data` 上是正常的。任何旧结果根都不得手工删除或移动。

```bash
Z=/data/zxyan/paper/opd/raw-zip/v10.55-20270105.zip
U=/data/zxyan/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.55-20270105-unpacked
sha256sum "$Z"; mkdir -p "$U" && python3 -m zipfile -e "$Z" "$U/"
PKG=$U/Transfer2byd
sha256sum "$PKG/probe/probe.yaml" | cut -c1-12      # 应为 0b1cc5be2eed（这份开工语只配它）；不是就停下，告诉研究者
# 清掉旧包留下的覆盖变量（代码只读路径表；设了且与表不同，p0 会判不过）
unset STUDENT_HF V104_STUDENT_HF V104_TEACHER_HF TEACHER_HF_QWEN3_32B STUDENT_REF_LOAD V104_CKPT_OUT PROMPT_DATA \
      V104_PROMPT_DATA V104_FROZEN_DIR V10_EVAL_DIR PROBE_PATHS_FILE PROBE_PATHS_OFF V105_SMALL_SMOKE V104_SMALL_SMOKE \
      V109_EVAL_SMOKE_MAX_NEW OPD_CLOUD_USER_ROOT PROBE_ROOT PROBE_RET_DIR PROBE_TMP \
      OPD_POOL_COPY PROBE_FAKE PROBE_SYNTHETIC OPD_SYNTHETIC
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare            # 先只看计划：status 应为 ok、problems 为空；然后先做本代码块下面“换包时”那一条，再往下进场
# 第 0 步 进场（用时不计入任何实验计时；说明见 $PKG/probe/stage/README.md）：只把本包路径表点到的模型、数据、题集从 /mnt/icd-sys/ 下本账号目录拷回 /data/ 下原路径，核对通过才往下走
# 首次上云先照 $PKG/probe/stage/FIRST-TRIP.md 做一次性检查（只用专用试验名，不动正式输出），记下通过与否：没通过就不做第六节的出场
# 告警（unknown-key、absent-*、external-link-skipped）把摘要记一笔后继续；必需输入缺失、空间不足、慢速、疑似读到缓存、冲突才停，原样报给我；报结果根已有文件也停下报告，不自己加 --ack-existing-results
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.55-20270105; mkdir -p "$STAGE_RECEIPTS"   # 回执目录：在包解压目录旁、四个数据根之外；进场、出场同用这一个
python3 -I -B $PKG/probe/stage/stage.py plan-in     --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py probe-speed --receipt-dir "$STAGE_RECEIPTS"
python3 -I -B $PKG/probe/stage/stage.py in          --receipt-dir "$STAGE_RECEIPTS"   # 通过后（下两行 source 之后）用 probe_run.py note "stage-in …" 只记件数、字节、实测吞吐
python3 -I -B $PKG/probe/scripts/cloud/layout.py prepare --apply    # 建目录；~/skill、~/multiagent.md 挪进 paper/skill/v10.55-20270105/（旧位置留符号链接）
source /data/zxyan/paper/tmp/v10.55-20270105/paths.env               # export OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP
export ORCH_BIN=$S/orchd.py
# tmux 的全局环境里还留着上一个包的路径，新开的会话会带进去，p0 就判不过（v10.19.1 真出过）：起 orchd 之前换成本包的
for v in OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP; do eval "tmux set-environment -g $v \"\$$v\""; done; tmux set-environment -gu PROBE_ROOT
tmux show-environment -g | grep -E '^(PROBE_RET_DIR|PROBE_ROOT|PKG|TD)='     # 应只有三行，都指着本包；不是就停下看
df -B1 --output=avail /data | tail -1      # 起 orchd 之前量：至少 235000000000（235 GB）；不够就先照下面“换包时”搬旧结果，还不够就停下告诉我
```

- **换包时：把跑完的旧结果搬走**（研究者 2026-12-22 定：结果不在 `/data` 长留，正本放 `/mnt`，要用时再拉回来）。`/data/zxyan/paper/opd/tools/store/README.md` 在，就照它“换包时”那一节做，没有别的包在跑才做，放在后台、至多 40 分钟。它不在、但 `/data/zxyan/paper/opd/raw-zip/store-tool-20261222.zip` 在：先核 sha256 是 `8b07efd1bc874efdd77dd1908fb81a0659105add68def7bac13f27e62dd9b26c`，对上就 `python3 -m zipfile -e <这个 zip> /data/zxyan/paper/opd/tools/`，照它“第一次用”那一节跑完自检再做；对不上或自检没过就跳过，在第一次汇报里说。两样都不在就跳过。做之前先看 `/data/zxyan/paper/opd/Transfer2me/` 下跑完的旧包：`md/` 里正式回传和补充卷都在、结果目录还在 `/data` 的，就在它的 `MOVE.txt` 末尾加一行那个结果目录名（写法如 `probe-v10-17`）；补充卷还没打的先不加，在第一次汇报里说一句。出错不耽误本包：记下最后 30 行，照常进场。除这个工具以外，不用任何别的办法删 `/data` 上的东西。
- `prepare` 报 `blocked` 时把输出原样报给我，不自己改路径。解压后先完整读一遍 `VERSION`（`v10.55 2027-01-05`）、`probe/README.md` 与 `probe/云端改代码指南.md`，不一致时先告诉我。`probe/README.md` 第 2 节列的任务链若与 `probe/probe.yaml` 不符，停下报告，不按旧表启动。小毛病你可以当场修，只照 `云端改代码指南.md`；旧包那套自修复的办法本包不用。
- **tmux 会话**（`SES`）：`paper-v10-55`。

## 三、起 orchd、任务顺序、自修复与 18 小时墙钟时限

- 照骨架第二节跑 `orchd.py init --td $TD --manifest $PKG/state/manifest.json --pkg $PKG --runtime $RT …`，`init` 后立刻登记 `mainguard`：
  ```bash
  NONCE=MG-$(date +%s)-$RANDOM; echo "主窗登记暗号 $NONCE"
  python3 -I $S/mainguard.py register --td $TD --nonce $NONCE --prompt $PKG/probe/主窗开工语.md
  python3 -I $S/mainguard.py status --td $TD
  ```
- **本包只计时，不判质量**。单机八卡，4B 学生、32B 教师，思考开、温度 1；四臂都不用投机解码，不能换布局、模型、题、参数。
  - `y2`：完整版，八张卡轮流写回答、打分、训练；教师从主机逐层流过每张卡；合并打分小步骤、分数二进制传、写完的卡先打分。普通 `y2` 留优化器。
  - `y1`：与 `y2` 相同，只是八张卡都等最后一条写完再一起打分。普通 `y1` 也留优化器。
  - `h53`：原样 slime-colocate 5+3；五张卡写回答、训练，三份教师各一张卡。`c62`：原样 6+2；六张卡写回答、训练，两份教师各一张卡。两对手不加我们的改动，不留优化器；学生池比例0.7，不写死词元数；教师每份0.85。
  - **普通 y2、y1、丁、t1、up-pack 的 y2：留卡 ON（OPD_OPT_STAY=1、TRACE=0，普通学生每卡池224000）；戊的 y2 整组三块 OFF、池349526；h53/c62 始终 OFF。** 开关由程序依格写入；别手设。ON 时写回答和打分阶段每张卡仍多占约6.16 GiB，不是泄漏；必须有原始 `optstay.jsonl`，OFF 不应出现这个原件。混开关的同一比较不合并，回本机裁决。

  - **甲**：`region-8k-y2-b*`、`region-8k-h53-b*`，10题×8答=80条，8192上限，LR 1e-6；2次预热、8次计时（钟不足全六格同减至6次）。各格自己预热就是门。
  - **乙**：`len-y2-b*`、`len-y1-b*`、`len-h53-b*`、`len-c62-b*`，30题×8答=240条，重放签长表，LR 0，上限16384；每档先1次不计时。2K、GSM8K、原长各3次计，16K 2次计；`c62` 只有GSM8K、16K，`y1/h53`四档。**丁**只有 `len-y2`，原长每条自己一趟，紧跟原长，同次起动各3次计，不能拆配。乙尾部一次原长×1/8不计时，开机×1/8也不计；不再计三种乘出来的假长度。
  - **戊**：`len-y2-480-b*`、`len-h53-480-b*`，60题×8答=480条，按登记前6个原长批两两并，8192上限、LR0、1次预热+2次计时，不追加尾更；两臂各三块、单独比。y2 池349526 是明确唯一例外，别缩池、别改份额，b18自己预热、最多两趟；不留卡不是失败。退回重排照计不算坏，队峰、等待均值/最大值、逐更退回、逐卡写/打分实峰和 `mem-sample.csv` 原件留下；没有独立的唯一等位条数就写没有。每次失败保存 `mem-plan.err` 末20行与原件SHA。

  - 任务链：P-BASE → P-STORE → P-ISO（iso、p0）→ GISO → P-BOOT（t1）→ GBOOT → P-TIME（内起 `up-pack` 和下表24格，一格一格）→ P-EDGE（只对账）→ P-SCORE（score）→ P-RT（RF）→ P-CLEAN。P-CLOCK 到第17小时交已有材料。本包没有 P-NEXT。**看到P-EDGE长时间等、卡在P-TIME名下是正常的**；虽然 `up-pack` 和乙、戊格名记在P-EDGE，全部由P-TIME起。不要重派或手动起格。p0 在正式起动钟之外预读32B教师权重进系统页缓存，最多3600秒，没读全不挡门；原生记录实读字节、时间和是否完整。不要将预读当成t1启动或保证此后始终缓存/省时，总任务钟照实记。
  - 全起得来时的唯一顺序（每块8格）：
    | 块 | 依次 | 乙档顺序（过滤本臂实际档） |
    |---|---|---|
    | b18 | `len-y2-b18` → `len-c62-b18` → `region-8k-h53-b18` → `region-8k-y2-b18` → `len-h53-b18` → `len-y1-b18` → `len-y2-480-b18` → `len-h53-480-b18` | 2K → GSM8K → 16K → 原长 → 丁 |
    | b19 | `len-h53-b19` → `len-y1-b19` → `len-y2-b19` → `len-c62-b19` → `region-8k-y2-b19` → `region-8k-h53-b19` → `len-h53-480-b19` → `len-y2-480-b19` | 16K → GSM8K → 2K → 原长 → 丁 |
    | b20 | `region-8k-h53-b20` → `region-8k-y2-b20` → `len-c62-b20` → `len-h53-b20` → `len-y2-b20` → `len-y1-b20` → `len-y2-480-b20` → `len-h53-480-b20` | 2K → GSM8K → 16K → 原长 → 丁 |

    三块必做，无备用块。长度表来自 `probe/scripts/exp/rivals/edge/lengths.tsv`；每次起动自己的replay和题摘要由程序核，不手改题窗、长度表或顺序。

  - **`t1`**（登记估约32分钟，保守台账35分钟，上限7200 s）：y2真起一次、更新两次；随后 32B 教师同批登记回答真打三遍。中间可能很久没有新日志或卡空着，核对时正常。不以沉默判卡死；10条旧快检只警告不挡门。四道真门都要有凭据：打分器核对同后端相合、两更480条逐条直传票、八rank两更留卡原件+摘要、每引擎真清空后本卡才扫且逐条一次；缺、到点没测、未读、代码错分开记。无速度梯子。t1 真起来跑过一趟便不再自起；只有半途被杀没留下自己的决定/结果才补一次。见 `[P-BOOT/t1] warning:` 不等于门失败；若 `no second t1 start; less than ... GB free`，不要强起，报告缺空间。
  - **`up-pack`**（登记一轮约2300 s即38分钟，保守43分钟；全格上限9000 s）：先 y2（×1/8、丁、16K），后 h53（×1/8、16K），核真实长度/分数/拼批/逐卡余量。没有c62、y1、甲、戊的单独开机格。日志 `up-pack <arm> 拼批 <pack>：{各档bool}` 是正常试格。在普通档真OOM或mem_plan infeasible时才退一级 16384→9216→one（一条一批），两臂从头各做，最多两次退级；只有最后16K放不下不退，单缺那一档写清 `does_not_fit`（y1、y2一同），除它外照跑。无结果/非OOM断掉照原规再起一次。保留首错和 `mem-plan.err` 末20行/摘要。试格失败、退级、本身预计不够显存都不是让你改配置的故障。

  - **GBOOT 先定 t1，up-pack 完再写格序锁**。决定写在 `$RT/results/probe-v10-55/P-BOOT/t1/` 选中的那趟 `y-fast-decision.json`，抄到 `_probe/y-fast-v1035.json`、`_probe/y-fast-once-v1035.json`（沿用技术名）；写成以后断了只补抄，不重判。第一个计时格起前一次写定 `_probe/v1055-order.json`，up-pack 收据读不出接着读最多两分钟。三个决定件与格序锁都不许改删；记 `label, arms, outcome_codes` 及格序 `up, out, skip, few_measure, clock_steps, rows`。
    | 看到什么 | 做什么 |
    |---|---|
    | GBOOT pass、锁 label=`甲＋乙＋丙＋丁` | 完整版允许，P-TIME 自己先起 up-pack；不手起。这里的甲乙丙丁是改动名，不是上面的计时分组。 |
    | GBOOT hold（没写出决定：y2没起来、门没读到或代码报错） | 只看 `why`、REQUEST 和小修规则；能修经 cloudfix 登记后 retry P-BOOT，不能修 decline。90分钟没有新的一趟，自动fail，照诊断回传交。 |
    | GBOOT fail 或 label=`没跑` | 一格计时都不跑；正式RF诊断(rc3)，照第五节当天交，云端让下一个包，不改门。 |
    | up-pack 只 5+3 没起来（boot_not_up / no_partner_left） | h53各格、甲y2、乙y1、戊y2随它不跑；剩 len-y2、len-c62。记out，不改臂、不重跑。 |
    | replay_gate_failed | 乙、戊全不开，只甲。写定后的修理也不改次序。 |
    | one_answer_per_micro_batch / does_not_fit | one舍普通2K、GSM8K，保留16K、原长、丁（戊/甲照原规）；只有16K放不下是该档缺，y1/y2同进退。看skip，不手工补。 |
    | clock_leaves_it_out / past_stop_new / would_end_past_return | 按已写定的钟和格序自舍；不修、不补、不填0。 |
  - **坏格/坏档**：甲每格当场最多补一次；第二次还坏空着，不牵后面的块。乙坏档只补尚未好的档，各先1次预热；同一档不拼两趟，时序第一份齐且好为准。丁或相邻原长坏，两个一起补（必须同一次起动）。戊单格最多两趟，b18双失败只少对应对；其余格照跑；钟不许就空着。半截崩掉时只认已连续完成且原生证据齐的档，写了rollout还没完成step不算；其余失格不借补。up-pack 若两趟才给结论，各趟 tried 与各自的留卡原件都交回，本机按原先后合并核一次，不重派旧已好试格。甲头次教师请求有重发算坏，第二次仍有照实记；乙/戊该档有教师重发算坏。包自己读凭据报错的不重跑，带原件和原因回来；稳态没过不改判式，GSM8K、16K 的稳态写“没评”照记，不为此补。
  - **格序、时限、长度、开关、对手、显存池、覆盖文件一律不改。** 不看中途输赢；每一格的真实有效性看甲 `v1035-validity.json`、乙戊 `start.json`；包内两份并排 `_probe/RF-v1035.json`（甲）、`_probe/RF-v1036-edge.json`（乙、戊），本机判词，不在云端下判。

- **门 `hold` 与当场小修（严格照 `probe/云端改代码指南.md`；只经 `probe/scripts/common/cloudfix.py` 这一条路）**：
  1. 门不设默认值；遇到状态码 `-1`（崩溃、卡死、启动即退、等资源超 120s、交接缺件、关口中止、题文件核对失败）时，判门任务原地每 60 秒轮询 `hold`（写 `_probe/hold-<门>.json`，不退出）。状态码 `0`（必须带证据）是有效定局，**绝不许修**。
  2. 格子、门前的步骤、计分或回传因执行故障失败、又是小毛病的，你不需等我，当场修。**每次心跳看一眼 `$RT/results/probe-v10-55/_probe/cloudfix/` 里有没有新的 `REQUEST-*.json`**（同时会有一条 orchd 报警）：调度件正停在那一格等你，**15 分钟内**没人认领就照原来的规则往下走。认领用 `cloudfix.py begin`，在它给的副本里改，填完 `FIX.md` 再 `apply`；换进去以后它自己重跑这一格。`P-RT` 正在打包时不要 `apply`，等它打完；真换了就重打一次。不打算修就马上 `decline`，省下等待。每条命令的写法和一个完整的例子在指南第 2、3 节，限额由工具自己数。本包格名前缀在小修工具中按块末词归组；有臂没跑而块不闭时，确需块内换件写 `--inside-block "为什么"`，不能假补齐；只按白名单。orchd 自动开的修复窗也照这一套，同时只许开一条。
  3. 会改变被计时的程序、跑什么跑多少跟谁比、或者判据和算式的，一律不修：`decline` 并写清病因和你认为对的值，留给下一版。门还在 `hold` 的写 `_probe/gate-decide-<门>.json`（`{"verdict":"fail","why":"..."}`），并记 `difficult.py new`。只有 `P-BASE` 不过时才整包停下等我。
  4. **停多久**：门一停住，`_probe/hold-<门>.json` 的 `why` 是原因、`left` 是还剩几分钟；心跳里 `gate-<门>` 那一行、`orchd` 任务 `P-GATE-<门>` 的日志是同一句。修好以后照下面“外来进程铁律”里写的改名重派，剩余时间从新的一趟结束重新算。90 分钟没有新的一趟起来，门判 `fail`（`…_repair_wait_spent`），直接交正式回传。
  5. **包里的文件只经 `cloudfix.py` 改**，格表、时限、清单和名单外的文件一律不动。没登记的改动会让下一格停队；不要自行重录防改锁来代替证据。改了什么由回传自动带回，供本机逐件复核；你再记一行修过哪几条：`python3 -I -B $PKG/probe/scripts/common/probe_run.py note "一句话"`。
  6. **串行账本**：同一结果根里换代码只有登记过的小修这一条路；不手改账本、不混格、不借旧票，不能用替身补证。
- **v10.55 的计时、余时与失败说明卡（`probe/README.md` 第 2、3 节，先读）**：
  1. **外来负载由代码按格处理，你和研究者都不用操作**：`iso`、`t1` 和每个计时格起跑前采 120 s，**只记录，不等、不跳格、不重跑**，多高都照跑；每格跑着时的外载也只记录，读数进回传，判词由本机算。**本包不设全局放行：不要写 `allow-loaded` 或任何放行文件**，机器受载也照登记跑。`GISO` 若 `hold`，把 `preflight.json` 的 `blocking_findings` 原样报给我。`GISO` 停在 `giso_cards_busy` 是别人的程序还在卡上：每 10 分钟看一次 `nvidia-smi`，卡一空就照下面“外来进程铁律”里写的改名重派 `P-ISO`；`iso` 记下的 0 自己不会变，不重派就会一直等到第 17 小时。
  2. **起跑核验**：`GBOOT` 核共用环境与锁页让出的拷贝路由。开工前的格解释器信号后端自检见第二节开头，不过就停、不起格。
  3. **时间**：ADD-2 全跑估约16.2小时（估不是测）；冻本未舍24计时格含起停约14.27小时，另有t1约32分、up-pack一轮约38分/退级可能更久、开工和收尾。up-pack结束只算一次，若当前钟加剩余估时超过16小时，严格从上往下舍：①甲全六格计时8→6；②丁；③ y1 2K；④ y1原长。只舍到够；过第4步不另舍，GSM8K/16K 的 y1、戊、甲、y2/h53/c62都不另舍。16小时起不开新格；已有起动的乙、戊只补允许的缺档，由 again 用 need_s 按实际缺档（含起动和预热）精确估，估不够就不补，第一次失败的证据与 cell_state=-1 照实留；外层第二道在没给need_s时只用该臂最小单档估时，不替代前道。17小时截止不动，P-CLOCK交已有材料，18小时硬停。**不要绕 again 手工起格**：若直接调用外层，可能放行超过17小时但最多不到40分钟的补跑；硬停不变。时钟未跑/未齐留空，不填0。甲一格上限4800 s，乙戊每次起动9900 s，t1 7200 s，up-pack 9000 s，都是防卡死门，不是计划时间。不要为了剩余钟改任何登记。
  4. **起 orchd 之前 `/data` 至少要空出 235 GB**（第二节代码块最后一行会量）：编排器空闲低于约 215 GB 时一个新任务都不派，本包自己另留 20 GB；只写日志和小表，t1 起之前还会再量这个20GB。不够，先照第二节“换包时”搬旧结果；搬完还不够就停下，把 `df` 的原样输出告诉我。
  5. **看着像错、其实是它本来的样子**：
     - t1 模型装载、核对三遍打分和两更中间有长时间没新日志；旧十条快检warning不挡门。未读/到点没测不同于已测未过；按门的明确结果，不凭沉默猜。
     - up-pack 试两臂、换手，日志可静一阵；普通档OOM自动退级、16K单缺不退级。保留首错，别手动给引擎或模型改参数。
     - h53、c62 专留教师卡等写完才打分；y2 某些卡正在打分，另外的仍写回答；y1 八张卡一齐等最后一条。普通ON写和打时优化器6.16GiB仍在，正常。
     - 戊 y2 池349526、OFF；真实退回重排和排队等位是要观测的，不杀引擎、不中断、不另开强制退回测试；强制小档试验不属于本云端计时。对手固定按0.7给池，不手调。三宽Y2的 `mem-sample.csv` 原样留云端结果，进 supp 清单另取，**不进正式保护回传**；收尾LF短表 `mem-sample-summary.json` 记每更写回答、打分、训练三窗，逐卡采样数、最高占用、最少空余MiB、原CSV字节数和SHA256。缺/坏只少显存观察，不改计时或借旧峰；8M原字符/7卷门不动。
     - 环境变量 PROBE_… 还是别的包的：原生代码已改用本包路径。按本包路径表核，不为这条警告修代码。
     - Ray日志转发中途断：原生收尾补取train-lost.log，原steps-live.jsonl及补全steps.jsonl、raylog-harvest.json照留；真正必需凭据仍缺才按无效，不把转发沉默当崩溃。
     - 一格快慢差很多是这包要量的，别因此动阈值。若确有本包残留或门/读证失败，记真实状况、按登记的门处理，不杀别人的进程、不人工接着起格。
  6. **`/data/zxyan/opd-runtime/frozen/v10.4`（2.8 GB）要在 `/data` 上**，缺了 `P-ISO/p0` 不过，整包停在 `GISO`：从 `/mnt/icd-sys/zxyan/` 下原样拉回，再照下面“外来进程铁律”里写的改名重派。
  7. **失败说明卡与代理说明入口**：每个状态不是 `1` 的格、没放行的门、被跳过的任务，代码当场写失败说明卡。**打 `RF` 之前**用 `failure_cards.py list / show / note` 给每张卡补写具体原因与依据（拿不准就写“没能核实”，不要猜）。主窗如需另写排查笔记，只许用 `python3 -I -B $PKG/probe/scripts/common/probe_return.py agent-note add <文件> --title "<标题>"`（合计上限 6 万字，自动脱敏并入 `agent-notes.md`）；补充数据目录只许用 `probe_return.py supp --in <目录> --tag <标签>`，**严禁手工打包 docx/tar**。
- **外来进程铁律（绝不自己杀进程）**：
  - **主窗与任何子窗绝不执行 `kill`、`pkill` 或全局 `ray stop` 关非本包进程**。
  - `P-ISO/iso` 只自己核外来 GPU 进程、NUMA 与交换区，再按上面第 1 条采 120 s 的外载，只记录；它**不停表等人**。`iso` 记 0 时 `GISO` 会 `hold`：把 `preflight.json` 的 `blocking_findings` 和等待记录 `_probe/v1014-wait-iso-*.json` 原样报给我。`P-ISO/p0` 报 `NEED-ENV.md` 时同样原样报给我。**占用清掉、缺件补齐以后你自己接着跑，不用等我**：先把 `$RT/results/probe-v10-55/P-ISO/iso/r1.final.json` 改名为 `r1.final.old.json`（没过的是 `p0` 就改 `P-ISO/p0/` 下同名的那一件；两格都没过就两件都改名），再 `python3 -I $S/orchd.py retry --td $TD P-ISO`；不改名直接 `retry`，程序会当它做完了跳过，`GISO` 就一直停着。`GISO` 每分钟自己重判，不用动它。
- **独占核与 18 小时绝对墙钟时限（等人不停表）**：
  - GPU 任务均已配好 `cpu_bind: gpu-numa, cpu_exclusive: true, cpu_count: 176`，不要改动。
  - 按 `probe/README.md` 的回传流程操作，任务与回传触发点见 `probe/probe.yaml`。

- **判了 `fail`、正式回传也交了，毛病后来修好了：从头再起一趟。** 同一个结果目录不能再用：正式回传交过以后，编排器不再恢复任务。

  1. 等 `P-RT`、`P-CLEAN` 都到终态，`nvidia-smi` 上一个进程都没有（别的包正在跑，就等它交完、清完再往下做），再关掉守护窗：`tmux kill-window -t paper-v10-55:orchd`。
  2. 三个目录改名，什么都不删：
     ```bash
     R=$RT/results/probe-v10-55; unset n
     unset PROBE_RET_DIR; for i in 1 2 3 4 5 6; do eval "$(python3 -I -B $PKG/probe/scripts/common/cloud_paths.py env | grep '^export PROBE_RET_DIR=')"; case "${PROBE_RET_DIR:-}" in */Transfer2me-V10.55) break;; esac; unset PROBE_RET_DIR; sleep 20; done     # 从路径表重取，至多读六次：窗口里可能还留着别的包的
     # 三个目录都在、回传目录是这个包的，才动手；.r1 已经在就用 .r2，不许覆盖。old_transfer.py 先改这一趟留在共享内存里的直传目录：名字按结果路径算，不改名，新一趟同名的格起不来；看不出是这一趟的一个不动，在这一行里报出来
     if [ -d "${PROBE_RET_DIR:-}" ] && [ -d "$R" ] && [ -d "$TD" ]; then n=1; while [ -e "$R.r$n" ] || [ -e "$PROBE_RET_DIR.r$n" ] || [ -e "$TD.r$n" ]; do n=$((n+1)); done; python3 -I -B $PKG/probe/scripts/exp/opd6/old_transfer.py "$R" ".r$n" /dev/shm && mv "$R" "$R.r$n" && mv "$PROBE_RET_DIR" "$PROBE_RET_DIR.r$n" && mv "$TD" "$TD.r$n" && echo "三个旧目录都叫 .r$n" || echo "停在上面报错的那一步，后面的没做：直传目录那一步报错，三个目录都没动，整段再跑一遍；还报错，或是改名那几步报错，把这几行原样给我"; else echo "什么都没动：路径表没读到，或三个目录不全（回传目录 ${PROBE_RET_DIR:-没读到}）。查清以后从第一行重来"; fi
     # 用 cloudfix.py 改过包里文件的，把改动的账带上；没改过的，这一行什么也不做
     [ -z "${n:-}" ] || [ ! -d "$R.r$n/_probe/cloudfix" ] || { mkdir -p "$R/_probe" && cp -a "$R.r$n/_probe/cloudfix" "$R/_probe/"; }
     ```
  3. 从本节开头的 `orchd.py init` 做起；第二节的解压、进场不重做。钟从头算，还是 18 小时。
  4. 前面的回传（`….r1`）留着，两次都交；第二次开头记一行：上一次停在哪道门、为什么、修了什么。

## 四、存放与清理（`P-CLEAN` 排在正式回传之后，受最终锁保护）

- `P-STORE`（`P-ISO` 之前）按 `probe/storage-plan.json` 把需要的模型与训练数据归位到 `/data/zxyan/model/`、`/data/zxyan/DATA/`，旧回传与 `orch-*` 归位；`model/` 里点名旧模型核对指纹相符才移入待删区（`P-CLEAN` 前随时可用 `python3 -I -B $PKG/probe/scripts/cloud/layout.py restore --apply` 挪回）。
- `P-CLEAN` 排在 **`P-RT`（正式回传 `RF`）之后**，由最终锁把关：只有正式归档已完成、任务全部到终态、无 `_probe/hold-*.json`、无在修（`_probe/selfheal-active.json`）且无本包残留进程时才真删，否则只写计划退 `0`。**本包不存检查点、不晋升学生；v10.11 的两个终点目录、v10.13 的 `P-LONG-A`、`P-LONG-L` 整个结果目录（`$RT/results/probe-v10-13/` 下，含存盘、`steps-norm.jsonl`、`train-args.txt`）及其它旧结果根任何情况下都不许手工删、不许手工挪**；删留表不符时报告，不手工补删。清理运行期间不要同时执行回传或补充回传命令。你和子窗严禁手动删挪 `/data/zxyan` 下的任何东西；唯一的例外是研究者 12-22 要求的存储小工具（第六节），它自己核对、自己记账，旧结果根也只由它搬。

## 五、正式回传、心跳与问题记录

- **正式回传**：全部写到 `/data/zxyan/paper/opd/Transfer2me/Transfer2me-V10.55/`。**本包不设分段回传**：正式回传 `RF` 由 `P-RT` 打出（至多 7 卷，各卷合计不超过 100 万字；原文另限 800 万字，原文过 100 万字先由程序去掉可重算明细，受保护件一件不去），`P-CLOCK` 在第 17 小时（61,200 s）强制归卷当时已有材料（打卷时正好有一格跑完就会打不成，它隔 60 秒自己再试，至多三次，不用管），不作正式验收；七检、读回后才记正式完成。清理之后另有一小份 `PURGE`（不超过 3 万字），也要交给我。若打包时报“超限”，代码会先把各卷原样存进 `retained-RF`（或 `retained-PURGE`）并指出最大的文件：把这条输出原样报给我，不要自己删字段重打。`RF`、`PURGE` 以及任何 `Rfix` 打出时，把文件名和字数告诉我。回传按 `probe/RETURN-REQUIREMENTS.md` 与 `probe/probe.yaml` 的触发点执行；不另开回传窗或验收窗。
- **回传格式照原来的**（研究者 12-29 定）：正式回传、补件（`supp-*`）、搬运记录都只交包自己打的 markdown 卷，就是 `md/` 里的 `.md`，分块、分多卷。不另存 docx、txt 或别的格式，不合并，不改名，不手工拼包；研究者自己从 `md/` 把每一卷取走。以前要是贴过一段“把回传卷另存成 docx”，作废。
- **回传要求写在包里**：回传清单是一张机器可读的表（必须交什么、来自哪里、怎样检查，`probe/RETURN-REQUIREMENTS.md`）。收尾时代码逐项自检，缺件在失败总览和 `MISSING.tsv` 里点名（每次都有三行全局缺件 transfer/entry、transfer/exit、operations/operator，不是故障，不用查），照常回传，不要为补缺件改代码（回传程序自己崩了除外：那是小毛病，照第三节修，再把 `apply` 印出的命令敲一遍）。
- **`P-RT` 失败怎么办**：`P-RT` 一失败，`orchd` 当场报警、自动开修复窗，不用等第 17 小时。先看它的退出码和 `md/`：

  - **退出码 3，`md/` 里有名字带 `incomplete` 的卷（`probe-return-v10.55-clock-…-incomplete-V01.md`；材料多的时候还有 `V02`、`V03`……，批号相同的是一份）**：诊断回传已经打好，不是故障。不修、不重跑；同一批号的几卷当天全交给我，再 `python3 -I $S/orchd.py accept P-RT --reason "诊断回传已交" --td $TD`。
  - **退出码 1，`md/` 里没有卷**：回传程序自己崩了。看 `P-RT` 日志最后一段，照第三节用 `cloudfix.py` 修一次。20 分钟修不好就不修了，跑 `python3 -I -B $PKG/probe/scripts/common/probe_return.py build --forced`：它绕开收尾时的判分重算，把手上的材料打成完整的卷（留 `RETURNED-clock.json`），当天交给我，说一句“这份是 forced”。
- **5 分钟心跳与看板**：心跳每 5 分钟写 `$RT/results/probe-v10-55/_probe/heartbeat.json`（含门等待与计时进度的 `cell-<任务>-<格>` 已起状态；查当前在等什么，看这个文件、`_probe/hold-*.json` 和 `_probe/v1014-wait-*.json`）。看板 `python3 -I $PKG/scripts/dash.py collect --td $TD &` 与 `python3 -I $PKG/scripts/dash.py serve --port 30390 &`，起不来记一行 `note` 即可。
- **问题记录（六要素必带）**：遇到的每一个问题当场用 `python3 -I -B $PKG/probe/scripts/common/probe_run.py note --who <窗名> "位置=... | 现象=... | 首错原行=... | 处置=... | 结果=... | 建议=..."` 记一行；若 `notes.md` 超 30 行，`P-RT` 前浓缩重记在末尾。

## 六、出场（正式回传生成并核验、`P-CLEAN` 也做完之后；用时不计入任何实验计时）

- 前提：第二节第 0 步的首次上云检查（`probe/stage/FIRST-TRIP.md`）已通过；**没通过就不做出场**，结果留在 `/data/` 下原处，并在回传说明里写一句“首次上云检查未通过，结果未迁到对象存储，留在本地”。本账号还有别的实验在写 `/data/` 时也先不做。
- 只跑下面三条：`plan-out`、`out`（都带本轮结果目录的 `--only`；本包不晋升学生，没有模型目录要迁），最后 `clean-inputs` 只预览（本版工具不执行删除，`--yes` 会被拒绝；要腾空间把预览清单报给我）。**主窗不跑 `clean-outputs`**——它只由研究者在确认上传队列已空、过了最短等待之后手动跑（`probe/stage/README.md`）。
- `out` 退出码 3（本轮范围迁完但有未决件）：把未决清单写进回传说明，不重试；其他非 0：停，原样报给我。`out` 的回读只说明当时读得到，不证明对象已持久化，所以 `/data` 上那一份不当场删。
- **搬走本包的结果**（研究者 2026-12-22 定）：`out` 通过之后（本包平常没有补充卷；真打过的，也先打完），看 `/data/zxyan/paper/opd/tools/store/README.md` 在不在。在：照它“跑完一个包以后”那一节做，只给本包的结果目录；它要求离 `out` 至少 30 分钟，搬之前两边重新逐件核对，有一件对不上就一件不删。下一个包已经等着开工就不等，由下一个主窗换包时搬。不在：结果留在原处，在回传说明里写一句“存储工具还没装，结果已拷到对象存储，`/data` 上那一份没删”。

```bash
STAGE_RECEIPTS=${U%/*}/stage-receipts/v10.55-20270105   # 与第 0 步同一个回执目录（U 见第二节）
REL=$(python3 -I -B -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); a=d["account_root"].rstrip("/"); print(d["dirs"]["results"][len(a)+1:])' $PKG/probe/paths.json)   # 本轮结果目录（相对账号根）
python3 -I -B $PKG/probe/stage/stage.py plan-out     --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py out          --receipt-dir "$STAGE_RECEIPTS" --only "$REL"
python3 -I -B $PKG/probe/stage/stage.py clean-inputs --receipt-dir "$STAGE_RECEIPTS"   # 只预览
```
