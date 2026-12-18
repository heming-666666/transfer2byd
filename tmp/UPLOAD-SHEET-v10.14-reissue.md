# 上传取回单：v10.14.1（重出的 v10.14；2026-12-17 15:37 封包，十段检查全过，可以上传）

> 已发的 v10.14 在云端没有正常提交：格用的 Python 3.12.7 没有 pidfd，P-BOOT 的臂守护一起就退出（rc 125），GBOOT 过不了，主矩阵不会开跑。这次重出的包叫 **v10.14.1**，由研究者重新提交。**包内的版本号仍是 v10.14**：`probe.yaml`、路径表、云端解压目录、任务目录、结果目录与回传目录的名字都和 v10.14 一样，只有 zip 名换了。重出说明在包内 `Transfer2byd/probe/REISSUE-v10.14.1.md`。命令里的 `<user>`、`<runtime>`、`<python.cell>` 执行前换成云端实际值。
> **已封包**：`paper/p01-opd-teacher/Transfer2byd/v10.14.1-20261217.zip`，6,371,838 字节，sha256 `0a4f5bd7674ab5f0bfd4b676c4e298cc2d11625516cf1ff865e5911e096fd6f6`（865 件，与包目录逐件相同）。上传前检查十段：前九段 12:01–13:34 过，第十段（云端模拟自检）因本机重启中断后 14:36 单独重跑、15:36 过，树与 zip 期间未变（`tmp/agentflow/EX48/gate14r-final2/summary.txt`）。Codex 上传前验收 `CX48` 的两条阻断已按“本版工具不执行删除”处置。

## 0. 重出包专用：开工前按顺序做（新加的五步）
**① 停掉旧的 v10.14，确认没有格在跑。**
- 若旧主窗还开着，告诉它“v10.14 作废，停止编排，不再开新格，不回传”，等它停下。
- 确认没有在跑的格、卡上没有残留（取自 `EX46/B.md` 第 4 条；`RES` 是旧结果根，通常是 `<runtime>/results/probe-v10-14`，以路径表为准）：
```bash
RES=<runtime>/results/probe-v10-14
for f in "$RES"/*/*/r*-a*/v12-executor.json; do [ -e "$f" ] || continue; d=${f%/*}; [ -e "$d/v12-drained.json" ] || \
  echo "running: $d pgid=$(python3 -I -c 'import json,sys;print(json.load(open(sys.argv[1])).get("pgid"))' "$f")"; done
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do
  a=$p; chain=""; while [ -n "$a" ] && [ "$a" -gt 1 ] 2>/dev/null; do chain="$chain $a"; a=$(ps -o ppid= -p "$a" | tr -d ' '); done
  echo "gpu-pid $p 祖先链:$chain"; done
ps -u "$USER" -o pid,lstart,args | grep -E 'orchd|probe_run|cell\.py|mopd_run|own_procs' | grep -v grep
```
- 判定可以往下走：没有任何 `running:` 行；`nvidia-smi` 没有计算进程、显存接近空；最后一条没有输出。否则先把原样输出报给总控窗，不要自己杀进程。

**② 旧运行留下的目录整个改名留存，不删。**（研究者说旧包没有正常提交，可能只有一点残缺；哪个不存在就跳过哪个。）
```bash
V=-void-20261217
for d in /data/<user>/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.14-20261216-unpacked \
         <runtime>/results/probe-v10-14 \
         /data/<user>/paper/opd/Transfer2me/Transfer2me-V10.14 \
         /data/<user>/paper/tmp/v10.14-20261216; do
  [ -e "$d" ] || { echo "没有 $d，跳过"; continue; }
  [ -e "$d$V" ] && { echo "已有 $d$V，停下报告"; break; }
  mv -T "$d" "$d$V" && echo "改名 $d → $d$V"
done
```
- 第一行是旧解压目录，任务目录 `orch-v10.14-20261216` 与旧运行状态都在它里面，一起改名。回传目录 `Transfer2me-V10.14` 若已有旧回传（`RETURNED*.json`）也改名，新包要从空的回传目录开始。
- **不要改名** `/data/<user>/paper/skill/v10.14-20261216/`：旧运行做过 `prepare --apply` 的话，`~/skill` 是指向它的符号链接，改名会断链；新包照用。旧的 `raw-zip/v10.14-20261216.zip` 不用动（新 zip 名字不同）。
- 改完把这几行输出带回给总控窗。

**③ 环境包不用重装。** 底环境 `Environment.zip`（`es-20261202-1`）与 KDFlow 叠加层 `Environment-v10.14-20261216.zip` 都和 v10.14 一样；已装过的照包内 `probe/README.md` 第 0.1 节核对后跳过。核不过才按第 2 节装叠加层，不现场修。

**④ 解包后、开工前，用格解释器跑一条新测试，确认修复生效。**
- 放 zip：`/data/<user>/paper/opd/raw-zip/v10.14.1-20261217.zip`；解压到**旧名字**的目录（路径表写死的位置）：
```bash
Z=/data/<user>/paper/opd/raw-zip/v10.14.1-20261217.zip
U=/data/<user>/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.14-20261216-unpacked
[ ! -e "$U" ] || { echo "旧解压目录还在，先做第②步"; exit 1; }
mkdir -p "$U" && unzip -q "$Z" -d "$U" && cd "$U/Transfer2byd"
PYCELL=$(python3 -I -c 'import json;print(json.load(open("probe/paths.json"))["python"]["cell"])')   # 即 <python.cell>
mkdir -p /data/<user>/v1014-check/home /data/<user>/v1014-check/tmp
env -i PATH=/usr/bin:/bin HOME=/data/<user>/v1014-check/home TMPDIR=/data/<user>/v1014-check/tmp \
  "$PYCELL" -I -B probe/tests/test_v14_pidfd_reissue.py --case supervisor
```
- 通过的样子：`supervisor_rc 0 child_started True start_receipt True drain_receipt True`、`supervisor_backend syscall-pidfd`（解释器自带接口时是 `python-pidfd`）、末行 `PASS v14 pidfd reissue supervisor`。它只起自己的假臂（`sh` 与 `sleep`），不用卡，几秒结束。
- 不通过（尤其是 `supervisor_rc 125` 或 `signal_backend=refused`）：停下，把输出原样带回，不开工。测完可删 `/data/<user>/v1014-check/`。

**⑤ 再按原开工语开工。** 把包内 `Transfer2byd/probe/主窗开工语.md` 交给新主窗（新会话，不接旧会话）。开工语第二节开头已写明“重出包、旧运行不续跑”，它的解压命令与上面第④步相同，已解压过就从核路径那步接着做。

**计划时长按全新开工算**：从新主窗开工起计时，不扣旧 v10.14 已用掉的时间；时间线见第 4 节。

## 0b. 进场、出场（EX50 填，EX54 改删除说明；工具终版 `tmp/agentflow/V1014R-MAIN/stage-final/`，`stage.py` sha256 `ba268ba6…3bcd`）
- 云端 `/data/<user>/{DATA,Benchmark,model,opd-runtime}` 已搬到对象存储 `/mnt/icd-sys/<user>/{同名}`；结果仍写 `/data/<user>/opd-runtime`，实验后再迁到对象存储。包内路径表与实验代码不改；进场、出场工具在包内 `probe/stage/`（DOT217/DOT219 做，总控窗定终版，EX50 并入）。进场、出场的用时都不计入任何实验计时。
- **首次上云检查（只做一次，先于进场）**：照包内 `probe/stage/FIRST-TRIP.md` 做：核对挂载类型与选项；四个子根两侧不是同一文件、本机子根与 `/data/<user>` 同设备、`/data/<user>` 可写；只用专用试验名和不超过 1 KiB 的假输入走一遍 `plan-in → probe-speed → in`，进场后造约 1 GiB 假输出走 `out`；等几分钟、最好换节点或重新挂载后两侧 `sha256sum` 一致且上传队列已空；同名异内容确实被拒且未覆盖。**没通过：不做出场，结果留在 `/data/<user>/`，回传说明里写一句。**
- **进场**（第 0 节第④步解压之后、开工语第二节 `prepare --apply` 之前；开工语第二节第 0 步已写好命令，主窗照做）：回执目录 `/data/<user>/paper/opd/Transfer2byd-unpacked/stage-receipts/v10.14.1-20261217`（解压目录旁、四个数据根之外，进场与出场同用这一个）；顺跑 `plan-in`、`probe-speed`、`in`。会拷回的（本机假根上按真表结构列出）：`Benchmark/opd-eval-v10`、`DATA/dapo-math-17k/dapo-math-17k.jsonl`、`model/` 下 `Qwen3-32B`、`Qwen3-14B`、`Qwen3-4B-Base`、`Qwen3-4B-tie-fixed`、`Qwen3-4B-torch_dist-es20261202-1`，以及 `opd-runtime/frozen/v10.4`；结果根 `opd-runtime/results/probe-v10-14` 记 `absent-output`。`unknown-key`、`absent-*`、`external-link-skipped` 告警记一笔后继续；必需输入缺失、空间不足、慢速（预计超过 90 分钟）、疑似读到缓存、冲突才停；报结果根已有文件也停下报告，`--ack-existing-results` 只由研究者或总控窗定。
- **出场**（正式回传与 `P-CLEAN` 都做完之后；开工语第六节）：主窗只跑 `plan-out`、`out`（`--only opd-runtime/results/probe-v10-14`），最后 `clean-inputs` 只预览；`out` 退出码 3（迁完但有未决件）时把未决清单写进回传说明、不重试；其他非 0 停下报告。`out` 的回读不证明对象已持久化。**主窗不跑 `clean-outputs`。**
- **本版工具不删除**（EX54 改，2026-12-17；Codex `CX48` 验收的两条阻断都在删除路径上，`clean-inputs`、`clean-outputs` 带 `--yes` 一律在碰文件前拒绝，正经修法留工具下一版）：出场 `out` 返回 0 且您确认对象侧文件可读后，如需腾出 `/data` 空间，按 `clean-outputs`、`clean-inputs` 不带 `--yes` 的预览清单手工删除本地件；模型与评测集等输入建议留着，下一个包可直接复用，省去再拉一遍。对象侧原件任何时候都不要删。预览命令（包根运行；`clean-outputs` 的预览默认只把出场完成满 30 分钟的件列为可清，最好先照 `FIRST-TRIP.md` 确认上传队列已空或另节点/重新挂载读回一致）：
```bash
cd /data/<user>/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.14-20261216-unpacked/Transfer2byd
python3 -I -B probe/stage/stage.py clean-outputs --receipt-dir /data/<user>/paper/opd/Transfer2byd-unpacked/stage-receipts/v10.14.1-20261217 \
  --only opd-runtime/results/probe-v10-14
python3 -I -B probe/stage/stage.py clean-inputs --receipt-dir /data/<user>/paper/opd/Transfer2byd-unpacked/stage-receipts/v10.14.1-20261217
```
  只删清单里 `"state": "eligible"` 的本地件；`preserved-*` 的都留着。fsync/fadvise 警告不是对象已落盘的证据；碰撞、不齐或只能读到缓存时宁可多留。
- 对象侧旧结果：若 `/mnt/icd-sys/<user>/opd-runtime/results/probe-v10-14` 已存在（旧 v10.14 的残留随搬家过去），先把 `ls -la` 输出报给总控窗，不自己动；否则出场会报冲突。
- 第 0 节第②步的旧目录改名只在目录存在时做；研究者说旧 v10.14 没有正常提交，多半只有残缺的一点或根本没有。

## 0c. v10.13 补评测（排在本包正式回传之后；占位）
- **上传本包时请顺手做一件事（只读、不占 GPU、约一分钟；研究者 12-17 14:40：云端输出要等下次提交实验包时才能给）**：在云端把 `tmp/agentflow/DOT221/out/LS-CHECK.md` 里那段只读脚本跑一遍（把第一行的 `<user>` 换成实际目录名），输出原样贴给总控窗。它只列出 v10.13 八个检查点在不在，不写任何文件。八个都在，补评小包 v10.13.1 才继续做；缺必需点就取消。
- **命令单另发，本节只说明先后次序。** 次序：本包正式回传 → 本包出场（`plan-out`、`out`）→ 补评测进场 → 补评 → 补评回传 → 补评出场。补评测也走三步进场（`plan-in → probe-speed → in`），用单独一个回执目录，不复用本包回执。
- 要拷回的八个检查点目录现场确认（取自 `stage-final/SUPP-EVAL-EXTRA.md`）：总控窗先在云端只读列 `ls -d -- '/mnt/icd-sys/<user>/opd-runtime/results/probe-v10-13'/*/*/`，用本次 A/L 的保存回执与目录内步号文件逐项对上 A-60/75/90/135/150、L-60/75/90；不按逻辑步猜 iter 数或检查点首尾，不因列表空就猜；一项找不到记 missing，不拿别的目录顶替。清单只填八行本机绝对路径（对象侧根换成 `/data/<user>/`，其余相对路径逐字保持），不写整个结果根，作为三步进场的 `--extra`。缺少这八个真实输入仍算必需缺项，不能用 `--ack-existing-results` 掩盖。锚点 A-75 重评，评测顺序不由工具改变。
- 补评出场：`plan-out`、`out` 只 `--only` 本次补评输出；`out` 回 3 时把未决件写进回传说明、不反复重试；`clean-outputs` 仍只由研究者手动跑。

## 1. 这次传哪几个文件（都在本机 `paper/p01-opd-teacher/Transfer2byd/`）
| 文件名 | 字节数 | sha256 | 用途 |
|---|---:|---|---|
| `v10.14.1-20261217.zip` | 6,371,838 | `0a4f5bd7674ab5f0bfd4b676c4e298cc2d11625516cf1ff865e5911e096fd6f6` | 实验本身（重出） |
- 不再传：`Environment-v10.14-20261216.zip`（939,176 字节，sha256 `ecf43553d70306a3a454466543deb8906724dced42154f638cf81bc9bf17f11a`）与底环境 `Environment.zip`（sha256 `90adf89444c339d3a11bf8b8836937b4656c145a4c1a1c972671ec1c00c445af`）云端已有；云端若缺叠加层，才把本机这份再传一次。
- 上传后在云端核一遍：`sha256sum v10.14.1-20261217.zip`，与上表一致才往下走。

## 2. 环境包
- 同 v10.14，见第 0 节第③步。只有叠加层没装过或核不过时，照 v10.14 原单装：`mkdir -p /data/<user>/paper/tmp/v10.14-20261216/env-v1014 && unzip -q Environment-v10.14-20261216.zip -d /data/<user>/paper/tmp/v10.14-20261216/env-v1014 && cd /data/<user>/paper/tmp/v10.14-20261216/env-v1014 && bash install.sh --root /data/<user>/paper/envs`；成功标志末行 `KDF-OVERLAY-OK …`，失败出现 `KDF-OVERLAY-FAIL`（KDFlow 四格跳过，其余照跑）。

## 3. 怎么开工
- 开工条件：第 0 节五步都做完；云端没有 v10.13、v10.14 的残留进程。
- 解压位置：`/data/<user>/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.14-20261216-unpacked/`（沿用旧名，路径表写死；以开工语为准）。
- 把包内 `Transfer2byd/probe/主窗开工语.md` 交给云端主窗，让它照着执行。

## 4. 预计墙钟与时间线（从新开工算）
| 时刻 | 发生什么 |
|---|---|
| 约 21.3 小时 | 计划跑完；其中必做部分约 13.3–15.7 小时 |
| 22.5 小时 | 停止开新实验 |
| 23.5 小时 | 强制回传 |
| 24 小时 | 硬停 |

## 5. 跑完带回什么
- 回传在云端的位置：由云端主窗在回传完成时报出（目录名仍是 `Transfer2me-V10.14`）；带回后放本机 `paper/p01-opd-teacher/Transfer2me/10-14/`。若那里已有旧 v10.14 的残缺回传，先在本机改名 `10-14-void-20261217/` 再放。
- 另外要拷的（上一包 v10.13 的，若还没拷）：两个长跑臂的 `steps-norm.jsonl` 与 `train-args.txt`，命令同 v10.14 原单第 5 节：
  `cd <runtime>/results/probe-v10-13 && for f in P-LONG-*/*/r*-a*/steps-norm.jsonl P-LONG-*/*/r*-a*/train-args.txt; do echo "=== $f $(sha256sum < "$f" | cut -c1-64) $(wc -l < "$f")"; sed 's#/data/[^/]*/#/data/<user>/#g' "$f"; done > /data/<user>/v1013-extra.txt`
- 云端先别删：第 0 节改名留存的 `*-void-20261217` 目录；`<runtime>/results/probe-v10-13/P-LONG-A/`、`P-LONG-L/`；v10.11 的两个终点目录；KDFlow 的 `k14` 状态目录（同一台机器重投、还要跑 KDFlow 时，先确认没有活的 KDFlow 进程，再手工删，位置见包内 `probe/README.md` 第 0.1 节）。

## 6. 已知限制（v10.14 原有 7 条照旧，另加 3 条）
1. KDFlow 只有第 1 块的读数；第 2、3 块记“撤格”是预期结果，不用补跑。
2. 同一台机器重投又要跑 KDFlow 时，先清 `k14`；不清只影响 KDFlow 四格。旧运行若已起过 KDFlow，残留状态可能让 KDFlow 报 `kdf_existing_slot` / `screen_requires_fresh_state`，只影响这四格。
3. 本包不产生 `steps-norm.jsonl`；v10.13 那两份要另拷（第 5 节）。
4. 回传目录所在的盘若不支持硬链接，最后时限那份最小诊断卷交不出，会报“未交付”；正常回传和完整的强制回传不受影响。
5. 极少数情况下会多收到一套完整回传；多出的那套用新编号，读哪一套都行。
6. 进度比计划晚约 5 小时、最后一个主格开跑时剩余时间正卡在等待线上，这个主格可能被跳过，记为“等待超时”。
7. “让出”格的结果里多一个 `sweep_errors`，只用来解释用时，不参与判定。
8. （新）臂守护修复在 8 卡真臂上只能在云端证；第 0 节第④步只证守护层。GBOOT 仍是 HOLD 或 FAIL 时停下报告，不放宽门。
9. （新）每个训练格目录多两份小文件：`own-cleanup.log`（一行：清理退出码与送信方式）与 P-BOOT 臂目录的 `arm-drain-signal.json`（送信方式凭证）。不进判定，不撑大回传。
10. （新）格结束后的进程清理现在真的会发信号并等它们退出（最多约 30 秒），每格的墙钟可能比旧包长这么多；每步计时不受影响（计时窗在清理之前已关上）。

## 7. 两个包一起传时（**接力启动尚未建好，建好并在本机模拟过之前这一节不可用**）
- 本次不适用：v10.14.1 单独上传。

## 8. 出了岔子告诉总控窗什么
- 第 0 节哪一步、原样输出（尤其第①步的 `running:` 行和第④步的测试输出）。
- 开工后第几小时、卡在哪一步（主窗报的步骤名原文），报错原文整段照抄。
- 回传有没有写完，有没有多出一套编号不同的回传。
- 云端有没有删过或改过任何东西，尤其是 `*-void-20261217` 目录、v10.13 的两个长跑目录和 `k14`。
- 不要在云端现场改代码或改环境；先报告，等总控窗回复。
