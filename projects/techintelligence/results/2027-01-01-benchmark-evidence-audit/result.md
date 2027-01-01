# Benchmark evidence audit: how much should we trust the chart?

**Bottom line:** A known benchmark can still be useful, but a high score alone does not prove general ability. Trust depends on task provenance, held-out checks, evaluator independence, scoring validity and whether the setup matches the intended use. A model can learn benchmark answers, and an agent can exploit a verifier; neither is evidence that every high score is contaminated.

**Scope:** All 18 rows in the [SpaceX Grok 5 launch comparison](https://spacexsi.com/news/grok-5), as shown in the supplied chart. Scores below are the chart's Grok 5 column for orientation, not independently rerun results. Public methodology was checked 1 January 2027. The chart alone does not identify every evaluator, split, harness or metric for every model. Where that is not verifiable, it is called out rather than assumed.

## How an evaluation actually works

1. **Freeze the configuration:** model snapshot, reasoning effort, agent harness, tools, prompt, context, time/token budget and data split. A model is not the same as a complete agent product.
2. **Run tasks:** supply the same inputs and permissions to each configuration. Record outputs, tool actions, failures, cost and latency. Repeat when stochastic variation matters.
3. **Grade:** run tests in an isolated verifier, compare answers with references, apply expert rubrics or ask judges to compare outputs. Record critical failures separately from partial credit.
4. **Aggregate:** specify denominator and weighting: mean rubric credit, full-task pass rate, Elo or a composite are different. Publish uncertainty, coverage, missing results and reproducibility details.
5. **Validate transfer:** test on new tasks from the target workflow, not used to tune the system. Inspect failures and human review, not just the leaderboard.

Illustration only: in 100 tasks with five equally weighted checks each, a model meeting four checks on every task gets 80% mean criterion credit but 0% all-pass. Another model fully passing 70 tasks and failing the rest gets 70% all-pass. A ranking can reverse depending on the metric. Pass@k asks whether at least one of k attempts succeeds; pass^k can mean every one of k attempts succeeds. Always check the benchmark's definition.

## Row-by-row audit

For each row, distinguish the **benchmark designer**, who defines tasks and grading, from the **runner**, who selected the model, harness and settings for a particular score. The original chart is a publisher's comparison; a third-party benchmark name does not automatically mean every cell was independently run by that third party. The sources below establish the benchmark design, not a complete audit of every chart cell.

### Overall

#### AA Intelligence Index v5.1.1 · 60 points in chart

**What and how:** AA combines nine evaluations into a 0–100 composite, with knowledge work, coding, science and general each weighted 25%. It is not a single exam or an accuracy percentage.

**Why trust it:** AA publishes component weights, task counts and methods, and runs its own evaluations. Inspect component scores and versions.

**Limits:** The index reflects AA's weighting choices; some tasks are private, English dominates, and several rows in this chart are already included. [Source](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

#### GDPx 1.0 · 30% in chart

**What and how:** SemiAnalysis aggregates professional-domain tasks across 11 domains, giving each domain equal weight and partners equal weight within a domain. Tasks can use binary or continuous grades; the default averages three attempts.

**Why trust it:** A cross-domain benchmark with specialist data partners offers a different lens from AA. The public dashboard describes the aggregation.

**Limits:** Equal domain weights are a design choice, not the share of the economy. The score does not mean 30% of jobs can be automated. Inspect domain breakdown and task rules. [Source](https://gdpx.semianalysis.com/)

### Coding

#### CodeBench 4.1 · 67.5% in chart

**What and how:** Cursor evaluates agents on ambiguous multi-file work drawn from real Cursor sessions, including editing and understanding code. Its published score reflects its evaluation criteria.

**Why trust it:** Real developer requests and versioned changes give it practical relevance for Cursor-like work. Cursor reports cost and token use alongside scores.

**Limits:** The task set is proprietary and Cursor designs the evaluation. Exact grading details and independent replication are limited; it does not establish quality on every codebase. [Source](https://cursor.com/cursorbench)

#### TeslaBench · 85.3% in chart

**What and how:** SpaceX describes a test of embedded software work on Tesla vehicles and Optimus. The chart reports a percentage, but the full task-level denominator and grading protocol were not independently verified.

**Why trust it:** Production-domain tasks could be highly relevant to that domain if the company description and test design hold.

**Limits:** No public complete task set or reproducible scoring protocol was verified. Treat the number as a vendor claim, not an independently reproduced result. [Source](https://spacexsi.com/news/grok-5)

#### SWE-Marathon v1.2 · 85.0% in chart

**What and how:** Abundant AI's benchmark asks agents to sustain progress on substantial software builds in executable environments, using layered verification against intended functionality.

**Why trust it:** Reference solutions and multiple checks can test more than short code snippets. The paper discusses observed agent failures and reward hacking.

**Limits:** Long tasks are few and expensive. The chart does not specify the exact harness, repeat count or whether its percentage is partial credit versus full completion; do not assume 85% of projects shipped. [Source](https://github.com/abundant-ai/swe-marathon)

#### Terminal-Bench 4.1 · 67.7% in chart

**What and how:** Agents work in a command-line environment. In AA's implementation, 66 tasks are run three times with mini-swe-agent; a pass requires all verifier tests to pass. Pass@1 averages individual attempts.

**Why trust it:** Separate verifiers and documented versions make success inspectable. AA publishes its harness choices and checks.

**Limits:** It tests terminal workflows, not exclusively code quality. Other harnesses and budget limits can change scores; chart setup should be confirmed. [Source](https://artificialanalysis.ai/evaluations/terminalbench-4-1)

#### FrontierSWE V2 · 71.9% in chart

**What and how:** Proximal Labs uses 34 difficult engineering and research tasks, with automated verifiers and scores between 0 and 1. Its published setup uses a 20-hour budget and reports mean@5.

**Why trust it:** The authors publish tasks, traces and verification design, including checks intended to detect shortcuts. Partial credit measures progress on difficult work.

**Limits:** The agent harness and long budget matter; a mean score is not the fraction of tasks fully solved. Hidden variations and verifier quality still matter. [Source](https://www.frontierswe.com/blog/v2)

### Knowledge work

#### APEX-Agents · 84.0% in chart

**What and how:** Mercor creates professional-service work scenarios spanning banking, consulting and law. Agents use files and applications; a model judge checks expert-authored rubric criteria. Mean Score and Pass@1 are distinct.

**Why trust it:** Practitioners author tasks and rubrics; an open subset and harness support inspection. Mercor distinguishes average criteria met from fully passing tasks.

**Limits:** The chart does not identify the scoring variant. A high mean can hide missing critical criteria. Full task set is not public, and judge errors remain possible. [Source](https://www.mercor.com/apex/apex-agents-leaderboard/)

#### OfficeQA Pro V2 · 78.9% in chart

**What and how:** Databricks tests grounded quantitative reasoning over a large document corpus. Pro V2 has 90 questions; agents retrieve evidence and calculate answers, with a published answer-scoring script.

**Why trust it:** A real document corpus and released data/scoring code make the task inspectable. The new corpus helps test transfer beyond older OfficeQA material.

**Limits:** The set is narrow and public. Access to search, parsing and code changes performance; a correct final number alone may hide poor reasoning. The chart does not specify the agent setup. [Source](https://github.com/databricks/officeqa)

#### AA-Briefcase v1.1 · 1822 Elo in chart

**What and how:** AA runs agents on business deliverables using provided files. It combines rubric-based success with pairwise judgments of analytical and presentation quality into an Elo-style rating.

**Why trust it:** AA documents the scenario setup, tools, judges and rating method; its evaluation uses multiple judges for pairwise assessments.

**Limits:** Elo is relative to a fitted scale, not percent correct. Private tasks limit reproduction, judge preferences can bias results, and tasks run independently rather than as a single multi-week project. [Source](https://artificialanalysis.ai/evaluations/aa-briefcase)

### Finance

#### DAYJOB: Finance · 51.7% in chart

**What and how:** Surge AI designs finance assignments from brief workplace requests. An agent explores a container of materials and produces files; the paper uses expert binary criteria and an all-criteria-pass definition for task success.

**Why trust it:** Expert-authored rubrics and a released harness and subset help audit realistic, underspecified work.

**Limits:** The chart does not identify whether 51.7% is full-task pass rate or partial criterion credit. These can differ greatly; verify the exact metric and harness before comparing. [Source](https://arxiv.org/abs/2610.01306)

#### DeepFinance · 63.1% in chart

**What and how:** DeepFinance tests end-to-end private-equity and investment-banking diligence using data rooms. Its paper describes 21 tasks and roughly 84 expert rubric criteria per task; configurations are run in native agent harnesses.

**Why trust it:** Expert criteria cover evidence selection, judgment and outputs rather than arithmetic alone.

**Limits:** Small task count, judge quality and different native harnesses limit model-only comparisons. A rubric percentage is not necessarily a completed-deal rate. [Source](https://arxiv.org/abs/2611.10926)

### Legal

#### Harvey LAB 2.0 · 2186 Elo in chart

**What and how:** Harvey uses 100 legal tasks across litigation, transactions, in-house and regulatory work. A generative reward model compares outputs; Harvey calibrates preference grading against lawyer comparisons. The chart reports an Elo-style rating.

**Why trust it:** Expert review of grading and comparison with lawyer preferences are meaningful validation steps. Harvey publishes its rationale and sample environments.

**Limits:** The grader and full task set are not public. Lawyer preferences can disagree, and Elo is relative, not legal accuracy or a pass rate. Rubrics released for examples are not the actual scoring method. [Source](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0)

### Science

#### LatchBio Suite · 45.1% in chart

**What and how:** LatchBio aggregates biological data-analysis evaluations across multiple capability tests, with model and harness configurations reported separately. The current site changes coverage and scoring by suite version.

**Why trust it:** A suite can reveal breadth across distinct scientific data-analysis tasks; the publisher exposes component results and coverage information.

**Limits:** The chart omits the exact suite snapshot and coverage. Current V1 excludes missing results from the weighted mean, so differing coverage can distort comparisons. It does not establish safe independent lab work. [Source](https://benchmarks.bio/)

#### BenchBench-Protocols · 64.3% in chart

**What and how:** BenchBench-Protocol derives 149 tasks from differences between published protocols and scientists' real modifications. Expert-reviewed weighted criteria assess written responses; the paper reports normalized rubric scores.

**Why trust it:** Real source material and domain-expert review anchor the tasks better than arbitrary trivia.

**Limits:** A written-response score is not observed laboratory performance. Rubric and judge validity matter; the chart does not specify grader configuration. No procedural instructions are reproduced here. [Source](https://arxiv.org/abs/2608.23898)

#### Terminal-Bench-Science · 78.6% in chart

**What and how:** This suite uses 70 expert-curated scientific workflows in a terminal. AA runs it with mini-swe-agent and checks each task with a separate verifier, averaging pass@1 over three repeats.

**Why trust it:** Executable checks and published tasks make successful outputs easier to audit than subjective ratings.

**Limits:** The verifier may miss scientific errors or reward a narrow solution. It measures the specified computational workflow, not discovery validity in the real world. [Source](https://artificialanalysis.ai/evaluations/terminal-bench-science)

### Reasoning

#### HLE-Diamond · 60.2% in chart

**What and how:** A refined 1,000-question set of difficult knowledge and reasoning problems; some include images. AA's implementation uses no tools and matches answers to references with an answer matcher.

**Why trust it:** Expert review and a defined answer set support repeatable scoring. The authors describe contamination and ambiguity reduction efforts.

**Limits:** A closed-answer test is not tool-using research. Image support and grader behavior matter; public questions may become familiar. AA's no-tools setup is not necessarily the chart's setup. [Source](https://www.lastexam.ai/blog/hle-diamond)

### Cybersecurity

#### DeepCVE · 58.1% in chart

**What and how:** General Analysis evaluates security patch quality on previously undisclosed vulnerabilities using tests for security properties and preservation of benign behavior. Its site distinguishes mean reward and pass rate, with public and private tasks.

**Why trust it:** Freshly sourced cases and held-out checks aim to reduce memorization and incomplete fixes; some tasks are public for inspection.

**Limits:** The screenshot does not say whether 58.1% is mean reward or pass rate, or which split was used. Verify the version and split. This is defensive patch evaluation, not general security assurance. [Source](https://deepcve.generalanalysis.com/)

## Can a model just learn the test?

Yes. There are several different mechanisms:

- **Legitimate skill learning:** training on similar tasks, such as code review, can improve general ability. This is not automatically cheating.
- **Contamination or memorization:** training data contains the exact questions, solutions, or closely related public repository patches. The score may overstate performance on genuinely new work. The model need not consciously recognize the test.
- **Benchmark-specific tuning:** developers repeatedly evaluate and optimize on the public test or its leaderboard. Even without verbatim answers, design choices can overfit the benchmark.
- **Test-time access:** a tool-using agent may be able to retrieve a public answer or reference patch. This differs from training leakage. Whether it is allowed depends on the rules; access controls and trace review matter.
- **Reward hacking:** the agent optimizes a check rather than the intended task, for example by producing an output that satisfies a weak verifier but fails the real requirement. A clean external verifier and review of traces reduce the risk.

A fixed public test is not useless. It can be strong evidence when the tasks are representative and the evaluation is carefully controlled. But its value as evidence of generalization falls if answers or repeated feedback influence training or system design. A lack of detected contamination does not prove absence.

### What reduces the risk?

- **Private held-out tasks:** keep prompts, solutions and grading criteria away from model builders. Report what fraction is private and whether the evaluator itself had access.
- **Fresh or time-split tasks:** use material created after the training cutoff; record dates and periodically rotate tasks. Freshness does not prevent later leakage.
- **Independent execution:** pin model versions, tools, budgets and grader; use the same harness for model-only comparisons. Separately test native products when the goal is product quality.
- **Robust grading:** use external verifiers, hidden variations, expert review and trace audits; check that valid alternative solutions are not unfairly rejected.
- **Cross-benchmark transfer:** check whether a gain on the public set appears on a new private set and real work. Compare confidence intervals and error categories.

These are mitigations, not proof. OpenAI's audit of SWE-bench Verified reported both contaminated examples and flawed tests; this is evidence about that benchmark, not proof that any row in this chart is contaminated. [OpenAI audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) · [LiveBench paper on fresh tests](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c6500b-Abstract-Conference.html) · [Contamination measurement research](https://arxiv.org/abs/2411.03923)

## How to compare two models fairly

| Question | What to check |
| --- | --- |
| Same exam? | Exact benchmark version, split and task coverage; missing is not zero. |
| Same conditions? | Harness, tools, retrieval, effort, time and retry budget. Labels such as max and xhigh are not standardized across vendors. |
| Same score? | Mean reward vs all-pass vs Elo, per-task vs per-attempt weighting, and any safety or blocking gates. |
| Independent? | Who built the tasks, ran the model, graded outputs and published the result? Look for third-party reruns and released traces. |
| Real improvement? | Uncertainty, repeat runs, paired task comparisons, performance on fresh work, cost per accepted result and human review time. |

A sound local experiment uses a held-out set of representative tasks, runs configurations under controlled conditions, and measures accepted outcomes and critical failures. Keep a development set for tuning and a separate final test set. If testing full agent products rather than base models, allow native tools but disclose the differences.

## Reading the chart without overclaiming

The AA Index already includes AA-Briefcase, Terminal-Bench, Terminal-Bench-Science and HLE-Diamond. Treating those rows as four independent confirmations of the index double-counts evidence. GDPx is a different composite from AA's GDP.pdf. A blank cell means no result shown, not zero. A bold winner is only a winner among the displayed scores, not necessarily statistically distinguishable. Some scores have different units and can never be directly averaged.

The [AA-only deep dive](../2027-01-01-artificial-analysis-benchmarks/result.md) explains its nine components and API cost/speed measurements. This audit adds the other chart rows and the contamination question. No model was rerun for this report.


## Primary-source reading notes

This is a reading guide to the 18 chart rows, not a claim that each has a peer-reviewed paper. The source type and version matter. For papers, the notes focus on task construction, experimental protocol, scoring and limitations. For proprietary or newer versions, use the official methodology instead. The chart's numbers were not rerun.

### 1. AA Intelligence Index v5.1.1 — methodology, not a single paper
[AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [v5.1 launch](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1)

Nine evaluations are grouped into knowledge work, coding, science and general capability; the categories each carry 25%. Component scores are transformed and combined. This is an index, not a percent of questions answered correctly. Its weights encode a judgment about what matters. Inspect the version and component scores before using it for a specific job.

### 2. GDPx 1.0 — publisher methodology
[GDPx dashboard](https://gdpx.semianalysis.com/) · [Design article](https://newsletter.semianalysis.com/p/gdpx-measuring-frontier-model-capabilities)

Specialist partners supply tasks in 11 domains. The published aggregation gives domains equal weight and partners equal weight within each domain. Different tasks use different grading rules; the dashboard documents rollouts. The design deliberately emphasizes domains expected to benefit from frontier intelligence. It is not an estimate of GDP growth or the share of jobs automated. Partner selection and small domain samples constrain generalization.

### 3. CodeBench 4.1 — proprietary evaluation, no standalone paper verified
[Cursor leaderboard](https://cursor.com/cursorbench) · [Cursor design article](https://cursor.com/blog/cursorbench)

Cursor links real development requests to committed changes and refreshes its private tasks. The suite tests multi-file work and measures correctness alongside resource and interaction measures. Cursor also compares offline results with live experiments. Private task sourcing reduces obvious public-patch leakage but limits independent replication. The design article is not a full 4.1 task release.

### 4. TeslaBench — vendor description only
[SpaceX launch](https://spacexsi.com/news/grok-5)

The publisher describes embedded software engineering work in the Tesla setting. No complete public task set, paper or independently reproducible scoring protocol was verified. Treat the score as a vendor-reported result, not an independently established measure. Request task counts, pass criteria and comparable runs before drawing strong conclusions.

### 5. SWE-Marathon — research paper; distinguish v1.0 from v1.2
[Paper](https://arxiv.org/html/2606.07682) · [Project and versioned results](https://www.swe-marathon.org/) · [Code](https://github.com/abundant-ai/swe-marathon)

The paper constructs 20 long-horizon tasks with human reference solutions, visible feedback and hidden verification. Its main experiment runs five trials per configuration/task and reports the fraction fully resolved. The authors audit trajectories for reward hacking and explicitly note detection can miss it. The paper's results are v1.0; do not apply its exact task counts or run protocol automatically to the chart's v1.2. Consult the versioned project result for the later run.

### 6. Terminal-Bench 4.1 — versioned methodology plus earlier paper
[Terminal-Bench 2.0 paper](https://arxiv.org/abs/2601.11868) · [4.1 publisher](https://www.tbench.ai/) · [AA 4.1 setup](https://artificialanalysis.ai/evaluations/terminalbench-4-1)

An agent gets a terminal environment and a task; a verifier tests the resulting state. AA runs 66 tasks three times with mini-swe-agent and averages single-attempt successes. Version 4.1 changes verifiers relative to 4.0. The paper describes 2.0, not the 4.1 task set. An isolated verifier is valuable, but a narrow check can still miss incorrect behavior.

### 7. FrontierSWE V2 — publisher's technical report
[V2 methodology and results](https://www.frontierswe.com/blog/v2)

The authors report 34 hard tasks and a default 20-hour budget with their Proximus harness. Each task returns a score from zero to one; the reported mean over repeated attempts is not necessarily the share of fully solved tasks. The report describes self-checks, hidden verification, context compaction and anti-shortcut measures. Harness and time budget materially affect results. No separate peer-reviewed paper for this version was verified.

### 8. APEX-Agents — research paper
[Paper](https://arxiv.org/html/2601.14242) · [Leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/)

The paper describes 480 tasks across banking, consulting and law. Professionals build work environments and criteria; agents use tools, then a judge evaluates outputs against rubrics. The study runs eight attempts per task, with distinct Pass@1, Pass@8, Pass^8 and mean scores. Independent expert baselining found some task defects. The chart does not identify which metric its percentage uses. Compare the same metric and judge.

### 9. OfficeQA Pro V2 — paper for original version plus code
[OfficeQA Pro paper](https://arxiv.org/html/2603.08655) · [Repository](https://github.com/databricks/officeqa)

The paper's original Pro split contains 133 grounded questions over historical Treasury bulletins. Answers are mostly numeric, graded by a deterministic comparison with normalization and specified tolerance. The authors test retrieval, parsing and agent choices; providing relevant pages improves accuracy, showing retrieval is part of the challenge. The chart names Pro V2, so the original paper's 133 questions should not be assumed to describe that version. Verify its split and scoring script.

### 10. AA-Briefcase v1.1 — private benchmark methodology
[AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) · [Launch and design](https://artificialanalysis.ai/articles/aa-briefcase)

Agents create business deliverables from shared scenario files. AA combines binary rubric checks with pairwise analytical-quality and presentation judgments into an Elo-style score. Tasks are run independently even when a scenario is organized over weeks. The public example is not the held-out official set. Elo is a relative scale, not percent correct; private data improves leakage resistance but limits replication.

### 11. DAYJOB: Finance — research paper
[Paper](https://arxiv.org/html/2610.01306)

Each task supplies an instruction, files and binary criteria. An agent works in a restricted container; a separate judge can inspect files and recompute values. The paper reports five attempts per task, equal task weights and strict pass only if all criteria pass. It also reports relaxed thresholds, which can conceal a decisive error. The released finance subset is smaller than the full set. The chart's precise scoring variant is not specified.

### 12. DeepFinance — research paper
[Paper](https://arxiv.org/html/2611.10926)

The authors use 21 end-to-end finance tasks, averaging 19 files and 84 criteria. Graders examine outputs, workflow and judgment; mean rubric credit is averaged across attempts and tasks. The study uses native agent harnesses and ten successful attempts per task, rerunning errors. This measures quality of a configured system, not the base model alone. The paper finds errors from choosing the wrong inputs even when arithmetic is correct. Small task counts and wide intervals matter.

### 13. Harvey LAB 2.0 — publisher methodology
[Harvey LAB 2.0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0)

Harvey compares legal work products head-to-head. Lawyers review outputs to calibrate automated preference graders, including judgments of usability and completeness. Elo expresses relative preference, not the proportion of legally correct answers. The publisher reports task and grader quality work, but its private evaluation and learned judge cannot be fully reproduced from the public blog. Lawyer preferences can vary by matter and jurisdiction.

### 14. LatchBio Suite — versioned publisher results and component papers
[Suite methodology and provenance](https://benchmarks.bio/)

The V1 overall capability score weights observed benchmark macro-mean pass rates by configured evaluation counts. Missing results are excluded subject to eligibility rules; model and harness are separate. The publisher points to individual benchmark papers rather than one universal suite paper. Different tasks test different kinds of biological data analysis. Verify the exact suite snapshot and coverage; it is not evidence of autonomous laboratory competence.

### 15. BenchBench-Protocols — research paper
[Paper](https://arxiv.org/html/2608.23898)

The paper derives 149 tasks from real modifications to published protocols and has relevant experts review them. Models write responses; an LLM judge scores weighted criteria on a 0/1/2 scale, normalized and averaged over ten attempts. The authors account for shared source protocols in uncertainty estimates. The test measures written reasoning, not physical lab execution; tool access differed across providers.

### 16. Terminal-Bench-Science 0.1 — task analysis and publisher method
[Task-level analysis](https://arxiv.org/abs/2612.11203) · [AA method](https://artificialanalysis.ai/evaluations/terminal-bench-science)

Seventy expert-curated scientific workflows run in terminals with task-specific tests. AA reports single-attempt success averaged across three repeats using mini-swe-agent. The task-analysis paper examines where scientific judgment and data constraints matter; it is not a guarantee that passing checks proves a scientific conclusion. Compare domain coverage and inspect failures.

### 17. HLE-Diamond — dataset and author methodology
[Authors' release](https://www.lastexam.ai/blog/hle-diamond) · [Dataset](https://huggingface.co/datasets/cais/hle-diamond)

A refined set of 1,000 hard questions is answered without tools in the authors' release evaluation. Answers are checked against references; some questions include images. Refinement addresses ambiguity, but public questions can eventually leak into training. This is not a test of live research or tool use. No separate Diamond paper was verified here; the release is the primary description.

### 18. DeepCVE — publisher methodology
[DeepCVE](https://deepcve.generalanalysis.com/) · [Design article](https://deepcve.generalanalysis.com/blog)

The evaluation asks for defensive patches to previously undisclosed vulnerabilities. Separate checks assess security properties and preserved benign behavior. Public and private tasks support different kinds of inspection; mean reward and all-pass rate are distinct. Fresh cases reduce exact-answer exposure, but verifier coverage and private-task selection remain limitations. The chart does not identify its split or metric.

## What the papers add

- **Measurement choices matter:** DAYJOB strict pass and DeepFinance average rubric credit answer different questions. A near-perfect deliverable can still fail a critical requirement.
- **Agent versus model matters:** DeepFinance compares native harnesses; Terminal-Bench's AA setup uses one harness. The former is closer to product use, the latter better isolates some model differences.
- **Task selection matters:** OfficeQA's retrieval ablations show that document parsing and evidence access change outcomes. SWE-Marathon's hidden checks and audits show why tests themselves need scrutiny.
- **Trust is graded, not binary:** A private benchmark can reduce exposure but is harder to reproduce. An open benchmark can be audited but becomes easier to train against. Neither alone establishes real-world reliability.
- **Version discipline:** Original research papers do not automatically validate later benchmark versions or every launch-chart cell. Look for the exact split, run date, harness, effort, attempts and scoring definition.

These source notes do not reproduce the benchmark datasets or imply that every chart cell was independently verified.
