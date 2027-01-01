# Artificial Analysis: how to read the benchmarks

**Bottom line:** Artificial Analysis (AA) measures several distinct things: task quality, agent behavior, API speed and cost. Its Intelligence Index is a weighted summary, not an IQ test or a percentage of work a model can do. For a decision, inspect the relevant component tests and then evaluate your own workflow.

**Scope:** Methodology reviewed 1 January 2027. The detailed breakdown below is for **Intelligence Index v5.1.1** as published when checked. AA changes suites and versions; use the methodology attached to the score you are reading. This is a methodology review, not a new model evaluation. [AA intelligence methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

## 1. What is actually being measured?

A benchmark is a set of tasks plus a scoring procedure. A model may answer a question directly or run inside an agent harness that supplies tools, files, a loop and a stopping rule. AA also measures API endpoints. A strong model, a well-designed agent and a fast serving provider are related but different things.

**Evaluation flow:** task and inputs → model or agent attempt → verifier or judge → per-task scores → aggregate index. The result depends on all five stages.

- **Task:** Is it a short question, a repository change, a document analysis or a multi-step workflow?
- **Environment:** Are tools, internet, images, code execution and time available? Which agent software and reasoning effort were used?
- **Grading:** Did an executable test pass, did an answer match, did a rubric judge award credit, or was one output preferred over another?
- **Aggregation:** How are individual attempts, categories and scores combined? Which failures receive zero?

AA's index is predominantly English and text-based. Some tests include images, but multilingual, speech and visual abilities are also evaluated separately. Do not treat the overall score as a comprehensive measure of all modalities.

## 2. Intelligence Index v5.1.1: the nine evaluations

AA weights four categories equally. Individual evaluations have the following published weights in the overall index. These are not nine equally weighted exams.

| Category | Evaluation | Weight | What the agent or model does | How to interpret it |
| --- | --- | ---: | --- | --- |
| Knowledge work | AA-Briefcase v1.1 | 15% | Produce files for realistic business tasks from supplied source material | Combined relative rating for analytical quality, presentation and task success |
| Knowledge work | AutomationBench-AA v1.5 | 5% | Operate simulated business apps through API tools | Objectives completed; zero if a guardrail is broken |
| Knowledge work | GDP.pdf v1.1 | 5% | Answer professional questions grounded in a long PDF | All-criteria-pass headline; partial-criterion score also reported |
| Coding | FrontierCode-AA 2.0 | 15% | Change real open-source repositories | Tests plus rubric; blocking failures score zero |
| Coding | Terminal-Bench 4.1 | 10% | Complete varied tasks in a terminal environment | All verifier tests must pass for a task to pass |
| Science | Terminal-Bench-Science 0.1 | 15% | Execute scientific research workflows in a terminal | Pass/fail task verification |
| Science | FrontierPhysics | 10% | Conduct an end-to-end physics research exercise and submit results | Verifier and blocking rubric checks gate quality credit |
| General | AA-Omniscience v1.1 | 15% | Answer factual questions or abstain | Accuracy and non-hallucination contribute separately |
| General | HLE-Diamond | 10% | Answer difficult expert questions without tools in AA's setup | Answer-matched accuracy |

AA scales the weighted composite to 0–100. A score of 60 is **not** 60% of all tasks solved, 60% intelligence, or a prediction of a 60% production success rate. The inputs use different scoring systems; do not average the displayed raw Elo values and percentages yourself. [Index overview](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [Versioned methodology and weights](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

## 3. What each test tells you

### Knowledge work

**AA-Briefcase v1.1: analytical deliverables.** AA describes 91 tasks across four business scenarios. Agents receive source files and produce deliverables; its sandbox has code tools but no internet. Tasks share a scenario context but are run independently, with standardized reference materials where needed. It is not a test of one agent autonomously managing an entire multi-week project. Rubric checks and pairwise judgments of analytical and presentation quality contribute to a combined Elo. A polished slide deck can still fail substantive checks. The score is relative to other submissions and the rating procedure. [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase)

**AutomationBench-AA v1.5: correct actions without collateral changes.** A 100-task private held-out set spans finance, HR, marketing, operations, sales and support. Agents use API tools in simulated apps. Programmatic checks examine the final state: objectives should become true and guardrails should remain intact. Any guardrail violation yields zero; otherwise the score reflects objectives completed. A hypothetical example is updating a requested record without changing unrelated records. This is closer to operational reliability than writing a good explanation, but simulated apps are not your production permissions. [AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

**GDP.pdf v1.1: document-grounded answers.** The model gets the original PDF and a question, can use code and document tools, and submits a text answer. AA evaluates 100 tasks across ten domains, five attempts each. A judge checks task-specific criteria against the PDF; headline all-pass requires every criterion. It is not the same as general web research or producing a final presentation. AA's harness and judging differ from Surge's, so their scores are not directly interchangeable. [AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [GDP.pdf paper](https://arxiv.org/abs/2607.11192)

### Coding

**FrontierCode-AA 2.0: could a maintainer merge the change?** The 132 tasks ask for changes to real open-source repositories. AA runs three attempts per task in its Stirrup harness. Held-out tests and a rubric check correctness and other requirements. A failed blocking check or flagged solution lookup gives zero; otherwise a weighted rubric provides credit. This is closer to reviewing a pull request than completing an isolated function. It is not Cursor CodeBench or FrontierSWE, and their scores cannot be substituted. [AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [Cognition's benchmark](https://cognition.com/blog/frontier-code-2.0)

**Terminal-Bench 4.1: can the agent operate a terminal?** The 66 tasks involve command-line work across different domains. AA uses mini-swe-agent and three repeats per task. All tests in a separate verifier must pass for an attempt to count. This is binary pass@1 averaged over attempts, not a measure of whether a human would merge the code. Verifier design matters: version 4.1 improves checks over 4.0. [AA evaluation](https://artificialanalysis.ai/evaluations/terminalbench-4-1)

### Science

**Terminal-Bench-Science 0.1: execute a scientific workflow.** Seventy expert-curated tasks cover life, physical, mathematical, engineering and earth sciences. The agent works in a terminal and the verifier checks outputs; AA averages pass@1 over three repeats. This measures computational execution under the provided setup, not independent validation of a scientific discovery. [AA evaluation](https://artificialanalysis.ai/evaluations/terminal-bench-science) · [Project](https://github.com/harbor-framework/terminal-bench-science)

**FrontierPhysics: produce research-style evidence.** AA uses 54 private tasks across nine physics domains, with three runs each. An agent submits results and a manuscript. Deterministic checks and expert-written blocking criteria must pass before rubric quality contributes. AA uses a panel of model reviewers; quality judgments and private tasks limit independent reproduction. The test is broader than answering a physics exam question. [AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

### General

**AA-Omniscience v1.1: know versus guess.** The 3,000 questions span 42 topics. Responses are classified against reference answers. Correct answers earn credit, incorrect answers are penalized in the net score, and abstentions are neutral. For the Intelligence Index, accuracy contributes 10% and the non-hallucination rate 5%. A cautious model can hallucinate less while answering fewer questions, so look at both accuracy and hallucination rather than only one. This is a closed-answer factuality test, not a guarantee against hallucination in open-ended work. [AA methodology and dataset](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

**HLE-Diamond: difficult reasoning and knowledge.** The refined set contains 1,000 questions, half categorized as reasoning and half as knowledge; 272 include images. AA evaluates without tools, matches answers to references and reports pass@1. Models without image support receive only the text for image questions but are still graded on all questions. It is not a measure of autonomous research or tool use. [AA evaluation](https://artificialanalysis.ai/evaluations/hle-diamond) · [HLE authors](https://www.lastexam.ai/blog/hle-diamond)

## 4. How scoring can change the answer

| Scoring method | Meaning | Common mistake |
| --- | --- | --- |
| Pass@1 | Fraction of individual attempts that succeed; repeated runs can estimate the average | Reading three repeats as three chances to succeed |
| Pass^k | Fraction of tasks for which all k attempts succeed, when defined this way | Confusing reliability across repeats with pass@k |
| Pass@k | At least one of k attempts succeeds, under the benchmark's stated estimator | Assuming the system knows which attempt is correct |
| Rubric / all-pass | Score criteria individually, or require every criterion to pass | Treating 80% of criteria as 80% of tasks fully complete |
| Elo / pairwise | Relative strength inferred from comparisons between submissions | Treating a rating as a percentage or universal unit |
| Guardrail gate | A critical failure can override otherwise good work | Assuming a high average means no serious failures |

Illustration, not measured data: if a deliverable meets four of five equally weighted criteria, it earns 80% criterion credit but fails an all-pass rule. If the missing criterion is a blocking safety or correctness check, a gated score may be zero. Always inspect the specific benchmark definition.

AA uses executable verifiers, answer matchers, rubric judges and pairwise judges in different places. Model judges can favor polished prose, misread evidence or share biases with contestants. Multiple judges and deterministic checks help but do not eliminate error. Some tasks are private to reduce contamination, which also limits public auditing. [AA grading and testing principles](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

## 5. Quality, speed and cost are different axes

- **Output speed:** tokens per second observed at an API endpoint, including reasoning tokens where reported. Tokenizers and workloads differ, so it is not a pure hardware comparison.
- **Time to first token:** wait until the first returned token; for reasoning models this can be a reasoning token. **Time to first answer token** includes the wait for reasoning before the answer.
- **Cost per task:** AA estimates a weighted average using actual token consumption and input, cached-input and output prices. A cheap token can still yield an expensive task if the model needs many tokens. Prices and cache assumptions vary by endpoint and context length.
- **Time per task:** AA estimates it from token counts and measured output speed. It is not a stopwatch for the complete workflow and can omit tool execution and human review.
- **Provider versus model:** the same model can be served by different endpoints with different speed, latency and prices. Compare the specific endpoint, effort setting and date.

[AA performance definitions](https://artificialanalysis.ai/methodology/)

## 6. Other AA indexes are not interchangeable

- **Capability Indexes:** professional lenses such as engineering, legal, finance/accounting and healthcare combine selected evaluations with domain-specific weights. They are not the general Intelligence Index. [Capability methodology](https://artificialanalysis.ai/methodology/capability-indexes)
- **Coding Agent Index:** compares complete coding-agent products or configurations, not just a model inside the same harness. AA runs FrontierCode separately for this index. A change in tools or agent software can change the result. [Coding-agent methodology](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)
- **Progress Index:** uses item response theory to link capability and task difficulty across overlapping evaluations, intended for historical comparisons. It is a statistical estimate, not a replacement for same-version present-day comparisons. [Progress methodology](https://artificialanalysis.ai/methodology/progress-index/)
- **Other modalities and specialized evaluations:** speech, image, video and separate domain tests answer different questions. Check whether a result is part of the index or merely displayed alongside it. [Methodology directory](https://artificialanalysis.ai/methodology/)

## 7. How to use the evidence in a real decision

1. **Define the job.** For a coding assistant, choose representative changes, bug fixes and terminal tasks; for an operations agent, define the intended state changes and forbidden side effects.
2. **Choose relevant benchmarks.** Use the Index for broad screening, then inspect the components closest to the job. Do not let unrelated strengths offset a critical weakness.
3. **Hold the setup constant.** Record model snapshot, reasoning effort, harness, tools, context, time and token budgets, and grader. Compare identical tasks and keep a held-out set.
4. **Measure outcomes.** Track fully accepted work, critical failures, human review time, cost per accepted task and end-to-end latency. Repeat tasks to expose inconsistency. Report uncertainty and inspect failures rather than overinterpreting small differences.
5. **Recheck in production.** A sandbox is not your environment. Use a limited rollout, review errors and monitor whether quality or cost changes as providers update models.

### Common traps

- **Version drift:** a score from v5.0.2 is not directly comparable to v5.1.1 if tasks, graders or weights changed.
- **Harness effects:** tools, retries, context management and turn limits can dominate a comparison. AA's own GDP.pdf implementation differs from the original publisher's.
- **Selection effects:** public tasks can be memorized; private tasks are less auditable. Neither guarantees real-world generalization.
- **Small gaps:** a tiny leaderboard difference may be sampling or grader noise. Look for uncertainty, repeated runs and practical effect.
- **Coverage gaps:** an English-heavy index cannot establish performance in Chinese, voice, image-heavy workflows or a particular enterprise domain.
- **Cost scope:** token cost is not total ownership cost. Tooling, retries, review, integration and failure handling matter.

## Sources and scope

Primary references are AA's [intelligence methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking), [benchmark overview](https://artificialanalysis.ai/methodology/), [index page](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index), and the linked benchmark authors. The version-specific counts and weights above are a snapshot of the published methodology, not independently rerun results. Some tasks and grading assets are private. No model rankings or API prices are assumed to remain fixed.
