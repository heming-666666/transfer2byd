# 下一步做什么（研究者只看这一张）

更新：2026-12-22 03:27（本机时钟；云端时钟比它快 13 小时。总控窗写）。以这张卡为准，细节看各包的上传取回单。
**清单已定**（裁决窗 02:22，02:54 补裁）：12 月保七个包。**这一版改了三处**：第三节加了基线的版本和取值对照；第二节写明哪些包已停在存盘点；1 月加了一条“对 `HybridFlow` 领先不到 20% 就补测”。
**现在的状态**：只有 v10.25 在往下走（两席审查加整链，封好为止）；别的包照您的意思停下存盘，等您看完计划再续。

## 一、云端跑 v10.23 的时候，您可以做的
1. **传两个文件**（都在 `Transfer2byd/`，传到云端 `/data/<user>/paper/opd/raw-zip/`）。只是传，不影响正在跑的包；**环境包先不要解压、不要装**，装要占满 16 个核。

   | 文件 | 字节数 | sha256 | 给谁用 |
   |---|---:|---|---|
   | `v10.17-side-20261222.zip` | 33,521 | `5cdeef8511e023772942915712ded4dae508635dfee6f2202a99b94e6d6de8a7` | v10.17，最急 |
   | `Environment-v10.30-nemo-rl-20261222.zip`（是运行环境，不是模型） | 5,256,634,199 | `1e507c1f9a0e8c256d922dde0042edb10a49dc4db78db997f6c104deed8f83c1` | v10.30 |

   **模型不用您传了，让云端自己下。**12 月只缺一个小的（0.65 GB，v10.29 包尾用）。把下面这段发给云端主窗，什么时候发都行；已经传过压缩包的话，跳过这段，告诉我一声：

   > 请下载一个小模型到对象存储。不动正在跑的包，不写 `/data/<user>/model/`。来源：Hugging Face 仓库 `jgeuter/qwen3-4b-dpace-thinking-b16-alpha0.3`，固定版本 `1eaec6ae162f34e9b0699730c57677951d03f7cb`；用云端现成的下载方式。放进新目录 `/mnt/icd-sys/<user>/model/Qwen3-4B-dflash-dpace-b16/`，目录已经存在就停下告诉我。只要三个文件，逐个核 sha256：`model.safetensors`（644,920,544 字节）`82b738e2eef724c09e1e831718a01d95cce14fdd515bbb65bb5ef6d8cfe67c89`；`config.json`（1,147 字节）`15cb6f4b3a351ba1e95dfcf751f4bc242b9359457becd9ae142e43a0672a3b1d`；`README.md`（1,552 字节）`f8074d08eb2f98ef5fa847454926c44977a7f3d5835697a8c866798a074b1dcc`。三个都对了，最后才在同一目录写 `SHA256SUMS`（三行，每行“sha256、两个空格、文件名”），再跑一次 `sha256sum -c SHA256SUMS`，把输出贴给我。有一个对不上，就只重下那一个；第二次还不对，停下，贴报错原文，不写 `SHA256SUMS`。

2. **回我两行字**，日历靠它校准：① v10.23 几点开跑、现在第几小时、跑到哪一格；② 云端 `df -h /data` 那一行（装上面的环境要 60 GB 空闲）。
3. **v10.23 一完就接 v10.17，不用等我**：取回 v10.23 时带上第五节的“补充卷”；结果目录出场后直接开 v10.17，**开的时候把 `Transfer2byd/v10.17-side-20261222.md` 全文贴给云端主窗**（把 `<user>` 换掉）。它准许主窗修小毛病，还会在计时前看一眼三种布局是不是都起得来；没贴也照常开。这是眼下最能省时间的一步，云端空一晚就少一个包。v10.17 最晚 12-23 12:00 开跑。
4. **v10.17 取回以后、v10.25 开跑以前**，机器是空的，装第 1 条的环境包，约 10 分钟。整段复制，只改 `<user>`：

   ```
   cd /data/<user>/paper/opd/raw-zip && N=Environment-v10.30-nemo-rl-20261222 && echo "1e507c1f9a0e8c256d922dde0042edb10a49dc4db78db997f6c104deed8f83c1  $N.zip" | sha256sum -c && python3 -m zipfile -e $N.zip . && bash $N/install.sh
   ```
   最后一行是 `== 安装：通过。…` 就好了。没过就把屏幕最后 30 行发我，不要手工改。
5. **有空再做：跑两条 Google Deep Research**（第七节，整段粘贴）。它们决定 C2 那句话能写多满、1 月先补哪个对手。结果存进 `paper/knowledge/external-experience/`，告诉我文件名就行。
6. **不用做的**：旧版 `v10.21-20261219.zip` 不要开；写稿日期您定，我不催。

## 二、计划（起止是估计，不是承诺）
收数两条线：12-28 12:00 前交回的进主表和结论；12-30 12:00 前交回的只填预留的数。

| 云端次序 | 包 | 回答什么问题 | 现在到哪 | 封好（目标） | 云端起跑（估） |
|---|---|---|---|---|---|
| 0 | v10.23 | 对 `KDFlow` 原版，我们快多少 | 云端在跑 | 已好 | 在跑 |
| 1 | v10.17 | 8K 主计时：对 slime 官方的分卡布局（`slime-static` 3/3/2）和共置布局（`slime-colocate` 6+2、5+3），各四块 | 已传 | 已好 | v10.23 一完就接 |
| 2 | v10.25 | 对 `HybridFlow` 原版（verl 自带的蒸馏训练器） | 第 7 版 03:15 冻结，在审、在跑整链，封好才停 | 12-22 夜，最晚 12-23 08:00 | 12-23 早 |
| 3 | v10.30 | 对 `NeMo-RL` 原版 | **停在存盘点**：第 7 版公共件并了一半，差说明文字、四个测试、整链 | 12-23 20:00 | 12-23 晚 |
| 4 | v10.20 | 同一套代码里，教师整个换进换出（外部建议的 `Yield-WholeSwap`）比我们逐层搬慢多少 | **收尾后停**：只留三对，显存预占已补；还没并第 7 版 | 12-23 夜，最晚 12-24 12:00 | 12-24 早 |
| 5 | v10.29 | **新方案快多少**：每波 240、360、480 答各三块；包尾三对对 5+3，再三格 6+2 | **收尾后停**：必跑段九格和包尾在假云端跑通；真卡还没上，还没并第 7 版 | 12-24 12:00，最晚 22:00 | 12-24 傍晚 |
| 6 | v10.21.1 | 2K、16K 两档下，对 `slime-colocate` 6+2 和 5+3 还快不快 | **停在存盘点**：对手的缓存已放大并测过，第 7 版已套上还没测；26 减到 21 格还没动手 | 12-23 夜 | 12-25 早 |
| 7 | v10.24 | 能装多大的教师 | **停下**：去掉 2 倍一档。本机第一道门红了三次，都是接线问题（计划没登记、端口被别的测试占了、结果目录没换新的）。加深后的教师在本机固定的 8 条上打分与原教师完全相同，但还没走到一次真更新。12-23 12:00 前两道门没过就进 1 月 | 12-25 20:00 | 12-25 夜 |

- **包什么时候传完**：按期的话，12-25 夜里、最迟 12-26 早上，七个包全部能传上云。
- **回传齐不齐，说不了“绝对”**：按“两家外来系统首跑失败率 25%、其余 15%”估，除 v10.24 外的六个包，12-28 中午前收齐约七成半（换序并去掉一段空等，原来是六成），12-30 中午前约九成九。
- **新方案怎样算验证过**：① v10.17 判胜（方案本身更快）；② v10.29 里每波 480 答的三对过线，480 不行用 360（空出的显存换来吞吐）。包尾对 5+3 的三对是加分，过了，摘要才加半句。
- **进 1 月的**：v10.27、v10.19.1、RLinf（只进附录，有余才跑）、AsyncOPD。已做的都存好了；12 月真空出槽，按 v10.17.2（v10.17 缺块才要）→ v10.29 补跑 → v10.27 → v10.19.1 补。
- **v10.20 提前的好处**：整教师换入至今一个实测数都没有，估它和我们可能打平（它 157–160 秒，我们实测 161.5 秒）。早一天知道，就早一天改设计和写法。按期的话它早回约 29 小时，v10.29 早约 5 小时，v10.21.1 晚一天，七个包仍在 12-26 早上跑完。v10.20 到 12-24 12:00 还没封好，就让 v10.21.1 先上。
- **停下的代价**：上面“封好”和“起跑”两列按不停算。v10.30 没有余量，停几小时，它和后面的包就晚几小时；云端有 v10.17 和 v10.25 顶着，大约到 12-23 晚才会空。**12-22 中午前恢复，影响最小。**
- **手下的代理**：恢复时同时只开 4–6 个，先 v10.30 和 v10.20，再 v10.29 和 v10.21.1。

## 三、外部建议逐条对照（`opd_icml2027_final_baseline_master_spec_for_agent.md`）
先说“Hybrid”：它是我们给 `slime-colocate` 起的旧名（学生训练和生成共用 6 或 5 张卡，教师常驻 2 或 3 张）。外部建议也把它列为**必跑**对照，所以实验留着，名字从这一版起改掉。它和 `HybridFlow`（verl 原版，v10.25）是两回事。

| 外部建议 | 我们的安排 | |
|---|---|---|
| 同步主表五家：`slime-static`、`slime-colocate`、verl、`KDFlow`、`NeMo-RL` | v10.17、v10.25、v10.23、v10.30，五家都在 12 月 | 一致 |
| 同栈消融：整教师换入（v10.20）、不锁页（v10.23）、限池（v10.27） | 前两样 12 月；v10.27 最晚 01-06，和它写的一样 | 一致 |
| v10.20 排在 v10.21 前面 | 原来排反了，现在对调：v10.20 在 12-24 早上跑 | 照改 |
| 2K、8K、16K 三档 | v10.21.1 | 一致 |
| 每波 240 对 480 | 提前到 12 月的 v10.29；限池对照留给 v10.27 | 比它早 |
| 真的 235B 教师，单机跑通 | 12 月先用 v10.24 量“能装多大”（把 32B 加深）；真模型定为 1 月必做，排在 AsyncOPD 后面（和它的次序一样）。零卡时评估 03:22 交了：有条件能做，估一步约 174 秒（158–209），建包 4–6 天，赶不上 01-10 的概率约一半，那就进附录。470 GB 由云端自己下，**现在先不用下**，等 v10.24 证明主机放得下；下载文字已备好（`tmp/agentflow/DOT320/out/CLOUD-PASTE-235B.md`） | 采纳，分两步 |
| 对手各挂一个“235B 必然起不来”的探针 | 不做：470 GB 摊到八张卡，每张约 55 GiB，整教师换入的对手多半起得来，写了会被推翻 | 不采 |
| `slime-async`、`AsyncOPD` | 前者已有（v10.13）；后者 1 月，用原版代码 | 一致 |
| 5.5 小时等墙钟的种子 2；MATH500、AIME、AMC23 评测 | 1 月 | 一致 |
| `RLinf` 只进附录，有余才跑 | 照它降级 | 已改 |
| 常驻教师显存比例 0.75–0.80 | verl 教师已用 0.80；5+3 是一张卡放一份教师，0.75 装不下，保持 0.85；1 月的长跑改 0.80 | 部分采纳 |
| verl 学生一张卡一份、显存 0.85；可选加测 4+4 分卡 | 照 verl 官方示例，两张卡一份，显存从 0.4 加到 0.6，已是需求的 1.4 倍；按估算不让它吃亏。分卡只测 6+2，表里写明只有一种 | 不采 |
| `KDFlow` 开休眠切换和动态批 | 休眠一直开；动态批开、关两份配置先各测一次，正式三格用快的 | 一致 |
| `NeMo-RL` 加测 0.80 | 保持官方的 0.60：池约 38 GiB，只要用 22.7 GiB，再大没用 | 不采 |
| CUDA graph 全开，verl 两个 KL 开关全关 | KL 开关都关，verl 学生引擎开了图；verl 的教师照官方默认不开，它只整段打分、不逐词生成，估计影响很小，没测过。生效值随 v10.25 回传带回来核 | 大体一致 |
| 外来系统要带回分段用时和显存峰值 | `NeMo-RL` 已有；verl 的分段用时已补进 v10.25；显存只有每张卡整格的峰值，分不到阶段 | 部分采纳 |
| 写“全网唯一、零先例” | 不写，一处都不写 | 不采 |

### 基线的版本和取值要不要向它对齐（12-22 03:27 逐项核过）
**结论：12 月不用改。**版本上我们和它相同或更新；它给的几条命令有两处照抄跑不起来。1 月补两件（见表后）。

| 系统 | 外部文件写的版本 | 我们实际钉的 | 上游最新 | 处理 |
|---|---|---|---|---|
| slime | `0b0c277`，Megatron-Core 0.19.2，SGLang 0.5.15.post1 | 三样都相同，就是正式版 v0.4.0（10-09） | v0.4.0 仍是最新正式版；主干多 36 个提交，标题里没有改蒸馏的 | 一致 |
| verl（`HybridFlow` 行） | v0.7 / v0.8.0 | **v0.9.1**（`1876b06`，09-20），vLLM 0.24，新版 V1 同步训练器 | v0.10.0（12-03） | 我们更新，不退回；升级见下 |
| `KDFlow` | v0.2.1，又写提交 `76a3286` | `ac187fb`（12-12，在 v0.2.3 之后） | `76a3286`（12-21） | 只差一个改说明文档的提交，代码相同 |
| `NeMo-RL` | v0.7 / v0.8.0 | `d9b737a`（12-18 的主干） | 正式版 v0.8.0（11-06） | 我们更新；稿里写明是主干提交，不是正式版 |
| `AsyncOPD` | 没写 | `db19a56`（10-28） | 就是它 | 一致 |
| 学生模型 | `Qwen3-4B-Instruct` | `Qwen3-4B` | 公开仓库里查不到前一个名字 | 同一个模型（起点 KL 都是 0.136992），稿里写 `Qwen3-4B` |

| 取值不同的地方 | 外部文件 | 我们 | 为什么不改 |
|---|---|---|---|
| verl 学生引擎 | 每张卡一份，显存 0.85 | 两张卡一份，0.60 | 官方示例就是两张卡一份、0.40；我们加到 0.60，缓存是需求的 1.4 倍。两张卡一份比一张卡一份快还是慢，没有实测 |
| `slime-static` 学生引擎 | 0.85 以上 | 0.60 | 8K 下 0.75 和 0.85 都实测爆过显存 |
| 常驻教师（slime） | 显存 0.78–0.80，每次预填 2,048 | 0.85，4,096 | 同步的短计时格没爆过；5+3 在 0.75 装不下；1 月的长跑改 0.80 |
| `KDFlow` | 学生 0.75，教师 4 卡一份、0.65，动态批开 | 两份配置先各测一次，正式三格用快的；教师 0.60 | 损失都是全词表反向 KL。它写的 `--kd_algorithm rkl` 不对：`rkl` 是损失名，要写 `--kd_loss_fn rkl` |
| `NeMo-RL` | 教师 4 卡一份，生成 0.80 | 教师 8 卡一份，生成 0.60 | 官方有现成的“32B 教 4B、单机 8 卡”配方，照它。外部文件的 `teacher.dtensor_cfg` 在我们这版里没有，已改名 `automodel_cfg` |

**1 月补的两件**
1. **verl 升级**。v0.10.0 的官方说明写：读采样概率的改法让生成少约 10% 的时间，还默认打开融合算子。12 月不升，环境和接线都要重做。规则现在就定：v10.25 回来，我们对 `HybridFlow` 领先**不到 20%**，1 月就补一个包，测 v0.10.0、一张卡一份学生、4+4 分卡，各三块；领先 20% 以上，只在稿里写清版本和日期。这条取代我先前说的“不到 15%”。
2. **`slime-static` 放大缓存**。0.75 爆的是一次 4.64 GiB 的申请，把每次预填的长度调小也许就放得下。1 月补一块，看它能快多少。早先估它最多快约 18 秒，那样我们对它的领先从约四成降到约三成半，结论不变。

我们比它多两个包：v10.29（验证新方案）和 v10.24（能装多大的教师），它的排程里都没提。

## 四、照实说的几件事
- **v10.25 差点白跑，已改**：HybridFlow 的 32B 教师照官方示例只给 40% 显存，每张卡光权重就占 30.5 GiB，剩下的放不下一条回答，引擎会直接拒绝启动，三个对照格全跳过。裁决窗发现，我复核成立；已改成教师 80%、学生 60%，配了起不来就报红的测试。以后每个包冻结前都逐个引擎算这笔账。
- **最大的风险是 v10.25 第 7 版**：后面五个包都要并它的公共件。它已冻结，审查和整链还没出结论。审出硬伤、12-23 08:00 前改不完，就拿第 6 版只改那处显存占比，单独封给您，不让云端空着。
- **整教师换入可能和我们打平**。真打平，论文就不能写“逐层搬比整份搬快”，只能写它省显存、能装更大的教师；v10.24 正好量这一条。
- **新方案还没有真机证据**：投机解码本机配对 1.43–1.62 倍；少算一遍前向结果逐位相同，但本机省的秒数波动太大，没过事先定的线，v10.29 不带，1 月再验；教师打分提速 12 月不带。哪样没过门就从 v10.29 包尾拿掉，其余照跑。
- **领先是对“照发布的样子跑”的对手**。谁把 5+3 改成边打分边训练，估计只慢我们 3%–6%，2K 和 16K 接近打平。裁决窗已定：C2 写明这个条件，1 月第一件实验就是我们自己把这个对手做出来量。
- **RLinf**：本机小模型上，它的生成和打分都真跑通，分数和独立计算对得上；三次起整圈训练都因为本机内存不够停下，**一次完整更新还没有真跑证据**。目前没碰到要改它核心架构的地方。
- HybridFlow、NeMo-RL 的多卡路线要到您的云机上才第一次真起，包头都放了冒烟格。

## 五、取回时多要一份“补充卷”（只有 v10.23、v10.17 要）
这两个包封得早，正式回传不带编排侧的记录。取回时请把下面这段原样发给云端主窗（最后一句只对 v10.17 有用，v10.23 留着也无妨；12-21 夜里加了两句，请用这一版）：

> 正式回传生成后，请另写一份自包含的“补充卷”，体例同 v10.15.1 的读者指南，放在 `md/` 下与正式分卷并列，并在 `RETURNED.json` 里列出。内容逐字收：`$ORCH_TD/notes/` 下的 `difficult/`、`guides/`、`outcomes/` 里的 DIFF 全文；`handover/` 里的修复窗交接报告；`requests/`、`msgs/`；`issues/issues.jsonl`；`watch/` 里的 ALERT、`handoff.md`、`log.md` 的尾 300 行；`sched/` 里 `alerts.jsonl`、`lifecycle.jsonl`、`timeline.jsonl` 的尾 300 行和 `state.json`；结果根 `_probe/failure-notes/` 与 `_probe/issues.jsonl`。每个失败格还要附上：第一处报错的时刻与原文所在的文件和行，以及报错前 15 分钟每张卡、每个角色的显存（按分钟取峰值）。路径写成 `/data/<user>/`、`/mnt/icd-sys/<user>/`，不写邮箱和账号。全文不超过 30 万字，超了就只留每件的头尾，并注明删了多少。另加一张表：每个让出格（`P-TIME/ls8-b*`、`P-TIME/y-pageable-b*`）结果目录里的 `sweeps.jsonl`，只取没有 `kind` 字段的行，每次扫描每张卡写一行 TSV：格名、第几步、卡号、`tokens`、`wall_s`、`embed_s`、`layers_s`、`head_s`、`copy_s_sum`、`overlap_s`。v10.17 另加一件：结果根下 `P-PAIR/pair1/` 最新一次尝试目录里的 `pair-result.json`，全文照收、不截头尾；这一格没跑成就写明原因。

## 六、规矩
- **云端小修**（v10.25 起自带；v10.17 用旁挂小工具，见第一节）：起格接线、进程收尾、取证、调度、回传、计分崩溃、测试可以改；被计时的训练和推理代码、实验参数、计时与判式、清理和安全检查不能改。每次改动的说明、差异、哈希都随回传带回，本机审过才收成新底版。
- **不要做**：不往 `/data/<user>/model/` 里放进或替换目录（新模型一律先下到对象存储，由包自己拉）；v10.23 不改包里的文件，v10.17 只能经小工具改；不手动跑 `probe_return.py build`；不删对象存储里的旧存盘（尤其是 v10.13 的八个）。
- **出了岔子**：报第几小时、卡在哪一步、报错原文。某一格显存不够（`OutOfMemoryError`），这一格记失败，别的照跑，不用现场改配置。
- 旧版 v10.21（sha256 `c119b23402421298d5ff7f5971dd138285d8768f817cb41b788385ff717d532b`）放着不启动：16K 一档的 5+3 缓存偏小，赢了也说不清；用 v10.21.1 代替。

### 云端存放（您 12-20 定的规矩）
- `DATA`、`model`、`Benchmark` 的正本在对象存储 `/mnt/icd-sys/<user>/`，`/data` 只放跑包时要用的那一份。
- `opd-runtime` 的结果：还有包在跑时，可以先留在 `/data`；全部实验跑完后都转到对象存储，`/data` 上的删掉，要用时再拉回来。
- 全部跑完那天，我给您一张逐目录的归位清单：先核对象存储里有没有，再列能删的。

## 七、两条 Deep Research（整段粘贴，只含公开信息）
**第一条：对手有没有把打分和训练叠起来**
> Survey systems for on-policy distillation (OPD) of large language models, where the student generates responses, a larger teacher scores them, and the student trains on the teacher's token log-probabilities. Cover papers and official open-source code up to December 2026, including ThunderSync (arXiv 2610.05935), KDFlow, AsyncOPD, OPPO, KAT, NeMo-RL, verl/HybridFlow, slime, Miles, OpenRLHF, TRL and any other you find. For each system answer, with a link and a quoted sentence or a file and line at a named version: (1) Does training start on responses that are already scored before the teacher has finished the whole batch? (2) Does the teacher score prefixes of responses that are still being generated? (3) Where do the teacher's weights live during generation, scoring and training: dedicated GPUs, sharded across all GPUs, shared GPUs, or host memory? (4) How many student updates old is the data when it is trained on? (5) Model pair, GPU type and count, response length, and reported time per update or tokens per second. Separate what the paper claims from what the released code does by default. Write "not found" when there is no evidence; do not infer.

**第二条：有没有漏掉的公开对手**
> List every publicly released system, framework feature or paper from June 2026 to December 2026 that speeds up on-policy distillation or multi-model RL post-training when a large teacher, reward or verifier model must share a small GPU cluster (8 to 16 GPUs) with the student's trainer and inference engine. Look at arXiv, OpenReview, OSDI, SOSP, NSDI, EuroSys, ASPLOS, MLSys, ICML, NeurIPS and ICLR 2026 and 2027, and the release notes of NeMo-RL, verl, slime, Miles, OpenRLHF, TRL, SGLang and vLLM. For each entry give title, date, venue status, link, official code link and licence, the main mechanism in two sentences, the strongest baseline it compares with, the reported speedup with its exact setting, and whether it supports a 4B-class student with a 32B-class teacher on one 8-GPU node. Rank by how directly it competes on time per update at zero data staleness. Mark anything you could not verify from the original source.
