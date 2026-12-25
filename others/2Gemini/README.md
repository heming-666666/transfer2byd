# paper_latex：写论文时的参考（related work、可比的 baseline、同类论文怎么写）

研究者 2026-12-25 要求建的目录，给论文写作窗口用。这里回答三个问题：

1. 还有哪些相近的工作要写进 related work；
2. 哪些系统可以拿来做 baseline 比较；
3. 同类论文是怎么写的：引言怎么一步步推进到自己的工作，每一节写什么，架构怎么介绍，实验怎么比，图怎么画，结论怎么措辞。

## 文件

| 文件 | 是什么 | 状态 |
|---|---|---|
| `deep-research-prompt-20261225.md` | 发给网页端 Gemini Deep Research 的任务书，整份发出去即可。只写公开的技术描述，没有我们的方法名、数据和结果 | 可发 |
| `01-related-work-and-baselines-20261225.md` | 子 agent 用同一组问题做的调研：漏掉的相近工作、baseline 候选表、谁和谁比过 | 调研中，总控窗核过再放进来 |
| `02-how-peers-write-20261225.md` | 子 agent 的写法拆解：一篇一张卡（摘要、引言、章节、架构图、实验、图表、措辞、相关工作），再加归纳，和对我们稿子逐节的建议 | 调研中，总控窗核过再放进来 |
| `gemini-deep-research-<日期>.md` | 网页端 Gemini 的结果，研究者拿到后放进来 | 等结果 |
| `03-merged-notes-<日期>.md` | 两份结果逐条对账后的合并版，写作时以这份为准 | 两份都到齐后由总控窗写 |

## 论文窗怎么用

| 要做的事 | 看哪里 |
|---|---|
| 改引言 | `02` 的归纳部分（引言的几种推进方式），再看对应那篇论文的卡 |
| 改方法和架构图 | `02` 各卡的“系统怎么介绍”“架构图”两项 |
| 排实验一节、定图表 | `02` 的图表清单；画图规范仍照 `../../playbook/05-图表规范与共用样式-2026-11-21.md` |
| 改 related work，答“为什么不跟某某比” | 先看 `../frontier/06-neighbors.md`（已核过的近邻表），再看 `01` 的新增条目 |
| 加 baseline | `01` 的候选表。加不加、排在哪由裁决窗口定，论文窗不自己加 |

## 使用时的限制

- Gemini 和子 agent 的结果都是线索。写进论文之前打开原文核对，核过的近邻补进 `../frontier/06-neighbors.md`，引用条目用 `../../skills/tools/fetch-arxiv-meta.py` 取。
- 学的是结构和写法，不抄句子。卡里的英文引句只用来说明写法。
- 别人的倍率和秒数不进我们的论文。我们自己的数字和禁用说法，以 `../../p01-opd-teacher/guidance/25-已核数字与禁用说法.md` 为准。
- 写作规范仍是 `../../p01-opd-teacher/guidance/14-写作结构与风格规范-2026-12-14.md`；这里的建议和它冲突时，提出来再定，不直接改稿。
- 早先的两份拆解继续有效：`../../p01-opd-teacher/research/07-论文拆解-实验设计与引言四要素-2026-10-27.md`、`../../p01-opd-teacher/research/30-对标并排拆解-AsyncOPD-KDFlow-2026-12-17.md`。

## Gemini 的报告写法部分太短时，接着发这一段

```text
Part C is too short. Without repeating Parts A and B, extend it: complete one full card (all ten items) for each of these papers: AsyncOPD, KDFlow, HybridFlow, RLHFuse, ReaL, RollPacker, BubbleSpec, DistFlow, FlexGen. For every introduction, go paragraph by paragraph and quote the sentence where the authors' own work first appears. For every figure and table in the main text, give its type, axes, message and caption style. Then redo the synthesis from the completed cards.
```
