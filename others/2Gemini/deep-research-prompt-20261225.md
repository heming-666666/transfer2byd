# Deep research task: systems for on-policy distillation of LLMs, usable baselines, and how such papers are written

You are helping a researcher who is preparing an 8-page machine-learning conference paper (ICML / NeurIPS / MLSys style). Work from primary sources: the papers themselves, their appendices, official repositories and documentation. Search up to December 2026.

Write the report in Chinese. Keep paper titles, system names, technical terms, section names and quotations in English.

## The topic

On-policy distillation (OPD) of large language models repeats three steps: a small student generates responses, a much larger frozen teacher scores every token of those responses, and the student trains on the scores. On one multi-GPU node the generation engine, the teacher and the trainer compete for the same GPU memory and time. Systems differ in where the teacher lives:

1. every role has its own GPUs, and the teacher is always resident;
2. generation and training share GPUs, and the teacher keeps its own;
3. all roles take turns on all GPUs, and the teacher is loaded only to score;
4. the roles run asynchronously, so the student may train on responses from an older version of itself.

The paper compares such layouts by wall-clock time per update, GPU memory and learning quality. The closest neighbouring field is RL post-training (RLHF, GRPO), where a reward model or an LLM judge plays a role similar to the teacher.

## What I already know

Do not summarise these again in Part A. Mention one only if you find a new version, a new venue, a code release, or a fact that contradicts its paper.

- **OPD and distillation systems:** KDFlow (arXiv 2603.01875), AsyncOPD (2606.24143), LoongSage (2610.16352), InfiX-V1 (2611.41324), Uni-MOPD (2611.34397), ThunderSync (2610.05935), DisaggKD (2610.17644), Streaming OPD (2611.22298), Asynchronous On-Policy Self-Distillation (2610.25880), SAVOR (2609.24141), Encore (2612.20324), REVO (2609.37500), Flash-OPD (2610.06105), Near-Policy (2605.05940), Distillation Without Completion (2612.07748), EasyOPD (2607.11012), the OPD survey (2604.00626), and the distillation recipes in NeMo-RL, verl, slime, Miles, TRL and SkyRL.
- **RL post-training systems:** HybridFlow/verl, OpenRLHF, DeepSpeed-Chat, NeMo-Aligner, ReaL, RLHFuse (stage fusion), PUZZLE, AReaL, StreamRL, RollPacker, Seer, Weave, RollArt, RLinf, DynaRL, DistFlow, BubbleSpec, LiveResize, CTRL (2611.27119), PivotRL (2610.16866), Clasp (2612.14743), TIDE (2611.17924), TAILROLL (2611.22206), TideRL (2608.10402), Pacemaker (2611.37166), Rollplex (2608.14498).
- **Memory and offloading:** ZeRO-Offload, ZeRO-Infinity, FlexGen, PipeSwitch, SuperOffload, vLLM sleep mode.

## Part A. Related work I may be missing

Find papers, technical reports, repositories and engineering blog posts that are not on the list. Give most weight to June 2025 to December 2026. Search along these lines:

1. OPD or online distillation systems that say where the teacher is placed, or that change when it scores.
2. RL post-training systems that share GPUs between a generation engine, a trainer and a third large frozen model (reward model, judge, verifier, reference model).
3. Systems that keep a frozen scoring model in host memory and bring it to the GPUs only when needed, whole or layer by layer.
4. Asynchronous post-training that measures how old a response is when it is trained on.
5. Studies that model or measure where the time of one post-training update goes.
6. Work from 2015 to 2024 that did something similar under another name (online distillation, teacher-student co-scheduling, model swapping, GPU time-sharing). A reviewer may raise it.

For each work give: title, authors' institutions, venue and status (accepted, preprint, blog), date, link; the mechanism in two or three sentences; the hardware and models; the one claim that comes closest to the topic above, quoted with its section; and what it does not do. Sort by closeness. Mark the five works that a reviewer would be most likely to name as "why did you not compare with this?".

## Part B. Which systems can serve as baselines

I need baselines that can be run as released, without changing their code, on one node with 8 GPUs, a student of about 4B parameters and a separate teacher of about 32B parameters.

1. **Candidate table.** For every system with public code, on my list or newly found: repository, latest release or commit and its date, license; whether it supports a separate teacher that is larger than the student; the exact official example or recipe file for OPD (path in the repository); the teacher's default placement; the loss (forward or reverse KL, full vocabulary or top-k); the inference and training backends; the smallest hardware in an official example; whether it prints time per step. Separate what the paper claims from what the released code does.
2. **Verdict per system**, with one sentence of reason: run as released / runs only after changes (say which) / cite only.
3. **Who compares with whom.** A matrix of the ten closest papers against the baselines each one used. For every cell, say whether the authors ran the official code, reimplemented the method in their own stack, or copied published numbers, and quote the sentence that says so.
4. **Fairness practice.** How do these papers justify the comparison: same model, batch, loss, engine version, tuned baselines, number of repetitions, error bars? Quote the best two or three passages.

## Part C. How papers of this kind are written

This part matters as much as Parts A and B. Give it at least 40 percent of the report.

**Papers to dissect, one by one:**

- closest topic: AsyncOPD (NeurIPS 2026), KDFlow (EMNLP 2026 demo), HybridFlow (EuroSys 2025), RLHFuse (NSDI), ReaL (MLSys), RollPacker (NSDI 2026), AReaL (NeurIPS 2025), CTRL (arXiv 2611.27119);
- systems papers at ICML: BubbleSpec, DistFlow, FlexGen;
- three more that you choose: papers on efficient training or inference that were an oral, a spotlight or an award paper at ICML, NeurIPS, ICLR or MLSys in 2024 to 2026. Say why you chose them.

If you cannot open the full text of one, say so and replace it.

**One card per paper, with these items:**

1. **Abstract.** The function of each sentence, in order (context, problem, gap, insight, method, result, implication).
2. **Introduction.** Paragraph by paragraph: what each paragraph does, what evidence it uses (number, figure, example, citation), and the sentence that leads into the next one. State in which paragraph the authors' own work first appears, how the problem was narrowed before that point, and how the contributions are listed.
3. **Section order.** All section titles, the approximate share of pages of each, and what the background or motivation section must establish before the design starts.
4. **Presenting the system.** The order used (goal, observation, key idea, overview, components, implementation, correctness), how each component is tied to a problem named earlier, and how a mechanism borrowed from earlier work is credited and separated from what is new.
5. **Architecture figure.** What it shows, how it encodes time, devices and data flow, where it is placed, and what its caption says.
6. **Experiments.** The questions asked, the order of the experiments, baselines, workloads, metrics, ablations, sensitivity studies, overhead and quality checks. Which experiment supports which claim?
7. **Figures and tables.** A list of every figure and table in the main text: type (timeline, stacked bar, line, scatter, table), axes, the one message it carries, and whether the caption states the conclusion or only describes the content.
8. **Wording of claims.** How speedups are phrased ("up to", average, range, per workload), how limits and negative results are reported, and which statements are hedged.
9. **Related work.** Where it is placed, how it is grouped, and two sentences that contrast the paper with its closest neighbour.
10. **Reviews.** If public reviews exist (OpenReview), what reviewers praised and what they criticised about the presentation and the experiments.

**Synthesis across the papers:**

- a table of the patterns shared by most of them, and the exceptions that worked;
- two or three distinct ways to build the introduction of a paper on this topic, each as an ordered list of paragraph functions with the paper it is modelled on;
- a recommended outline for an 8-page paper that compares teacher layouts for OPD: sections, page budget, and the figure or table each section needs;
- the set of figures you would draw, each with its type, axes and message, and a published example to look at;
- the ten most useful habits to copy and the five most common weaknesses to avoid, each with a source.

## Rules for the whole report

- Open the original paper or repository for every factual statement, and link it. Do not rely on search snippets or on other surveys.
- Quote briefly (at most 25 words per quotation) and give the section, page, table or figure number.
- If something is not stated, write "not found". Do not guess, and do not fill a gap with a plausible value.
- Keep the paper's claim, the released code's behaviour and your own inference apart, and label the inference.
- Check venue and acceptance status on the official page. Label preprints as preprints.
- When you report a speedup, always name the baseline, the hardware, the models and the workload.

## Output

1. One page of key findings: the works I most need to add, the baselines I most need to run, and the writing advice that matters most.
2. Part A, Part B and Part C, with the tables and cards above.
3. A final list: claims you could not verify, papers you could not open, and what to search next.
