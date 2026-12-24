> **作废（12-23 22:19）**：改用同一个文件夹里的 `start-v10.23.1-20261223.md`（zip 没动；新版末尾多一步“补充卷”）。已经贴过这一份的不用重来，跑完再把新版的第六步单独贴给同一个主窗。

# 开工：v10.23.1（开一个新主窗，把下面方框里整段发给它；别的都不用贴）

| 包 | 打包时间（本机） | 字节数 | sha256 |
|---|---|---:|---|
| `v10.23.1-20261222.zip` | 2026-12-23 04:19 | 7,245,625 | `8cea34c3c931539f4bd88262164950b3fadad917a294fbbea2fc5f792b53e958` |

- 先把这个 zip 传到云端 `raw-zip/`。上一个包还在跑也可以现在就发这一段，它自己会等；一次只提前开一个。
- 不用再另外贴 `probe/主窗开工语.md`、清变量那一句、`wait-then-start`、`store-tool`：都在里面了。

```text
你是实验包 v10.23.1 的主窗。研究者只发这一段，中间不会再补发别的，夜里也不在旁边。下面和开工语里写明要停下等研究者的，照停；没写的自己定、接着做，别停下来问。按次序做，一步做完再做下一步。

一、核包。传上来的必须正好是最新打的那一个：v10.23.1-20261222.zip，打包时间 2026-12-23 04:19（研究者本机时间），7,245,625 字节。
A=$(ls -d /data/*/paper/opd/raw-zip 2>/dev/null | head -1 | cut -d/ -f3); echo "账号目录 $A"
Z=/data/$A/paper/opd/raw-zip/v10.23.1-20261222.zip
echo "8cea34c3c931539f4bd88262164950b3fadad917a294fbbea2fc5f792b53e958  $Z" | sha256sum -c
印出 OK 才往下做。文件不在，或者不是 OK，就是没传、没传完，或者传成了别的版本：停在这里，把输出原样告诉研究者，不解压、不拿别的 zip 代替。

二、等上一个包跑完。照计划上一个是 v10.30；正在跑的要是别的包，就以它为准。没有别的包在跑，直接做下一步。
等的时候每 10 分钟用 sleep 等一次，只用只读命令看下面三条。不解压、不装环境、不搬结果、不起任何程序，也不碰那个包的目录、窗口和进程。
1. 八张卡都空：nvidia-smi 里没有计算进程，每张卡已用显存不到 2 GiB。
2. 那个包的任务都收尾了：python3 -I /data/$A/.claude/skills/multi-agent-orchestrator/scripts/orchd.py status --td <它的任务目录>，“== 任务：”那一行里没有 running、reserved。
   任务目录在 /data/$A/paper/opd/Transfer2byd-unpacked/ 下面，形如 Transfer2byd-v10.30-<日期>-unpacked/orch-v10.30-<日期>。守护进程（orchd.py daemon）、看板和窗口跑完也不会自己退，不算没跑完。
3. 它的正式回传写完了：/data/$A/paper/opd/Transfer2me/Transfer2me-V10.30/ 或它的 md/ 里有 RETURNED.json（只有 RETURNED-clock.json 不算）。
三条连着两次（隔 10 分钟）都满足，就往下做。第 1 条加上第 2、3 条里的任意一条，已经满足满 1 小时，也不再等，照样往下做，第一次汇报里写清缺的是哪条、当时看到什么。
只有第 1 条满足、另两条都缺，多半是那个包停在一道门上等人：把看到的原样告诉研究者一次，接着等；它最晚第 24 小时会自己收尾。那个包留下的东西一件都不动。

三、清掉上一个包留在 tmux 里的路径变量（v10.19.1 开工时因为它多花了约 20 分钟）。
for v in PROBE_RET_DIR PROBE_ROOT PROBE_TMP PKG TD ORCH_TD RT; do tmux set-environment -gu $v 2>/dev/null; unset $v; done

四、解压，读包里的开工语。
U=/data/$A/paper/opd/Transfer2byd-unpacked/Transfer2byd-v10.23.1-20261222-unpacked
mkdir -p "$U" && python3 -m zipfile -e "$Z" "$U/" && cat "$U/Transfer2byd/VERSION" && cat "$U/Transfer2byd/probe/主窗开工语.md"
印出来的开工语就是研究者发给你的开工语，从头到尾照它做（它自己写着要解压，再解一次也没关系）。另外记住这几条：
- 它第二节代码块里 export ORCH_BIN=… 那一行跑完、起 orchd 以前，再跑下面两行，把 tmux 的全局环境换成本包的：
for v in OPD_RUNTIME OPD_ENVS OPD_ENVS_ROOT PKG TD ORCH_TD RT PROBE_RET_DIR PROBE_TMP; do eval "tmux set-environment -g $v \"\$$v\""; done; tmux set-environment -gu PROBE_ROOT
tmux show-environment -g | grep -E '^(PROBE_RET_DIR|PROBE_ROOT|PKG|TD)='     # 应该只有三行，都指着本包；不是就先弄对再起 orchd
- “换包时：把跑完的旧结果搬走”那一条照做。小工具在 raw-zip/store-tool-20261222.zip，研究者不会再单独贴它的说明。
- GISO 停住时照报；占用清掉了，或者缺的文件补齐了（frozen/v10.4 不在 /data 上，就自己从 /mnt/icd-sys/$A/opd-runtime/frozen/v10.4 原样拷回来），自己接着跑，不等回话：先把 P-ISO/ 下没过的那一件 r1.final.json 改名成 r1.final.old.json，再 orchd.py retry --td $TD P-ISO。

五、第一次汇报的第一行写：包 v10.23.1，打包时间 2026-12-23 04:19，zip 的 sha256 前 8 位 8cea34c3，已核对。
```
