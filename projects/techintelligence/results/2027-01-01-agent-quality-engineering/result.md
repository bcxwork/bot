# Agent quality engineering: define, measure and improve production agents

Technical deep dive | 1 January 2027

## Bottom line

The hard problem is not giving an agent a single score. It is proving that a configured agent achieved the intended outcome, used authorized tools correctly, reported what actually happened, and remained useful at acceptable cost and latency. A platform must do this across different customer instructions, data and integrations, including unattended runs with no user feedback.

The [Atlassian Principal ML Engineer role](https://www.atlassian.com/company/careers/details/27455) is a useful concrete specification: own the measurement architecture, sampling, grading, experiments, release gates and drift detection for configurable Rovo agents. The role explicitly calls out routing, tool reliability and unattended automations. The design below is a proposed reference architecture, not a description of Atlassian's private implementation.

**Recommended starting point:** build a small task-and-outcome evaluation loop before attempting a universal quality score or model training. Use deterministic checks for observable state and permissions, calibrated model judges for nuanced judgments, and human review for uncertain or high-risk cases.

## 1. What the role owns

| Responsibility | Practical output | Failure if neglected |
| --- | --- | --- |
| Define quality | A task contract and multi-dimensional scorecard | A fluent answer is mistaken for a completed action |
| Measure it | Versioned datasets, trace capture, calibrated graders and sampling | A dashboard improves while important cohorts regress |
| Improve it | Failure taxonomy, targeted fixes and controlled experiments | Prompt changes are based on anecdotes |
| Ship safely | Release gates, canaries, rollback and monitoring | New model or tool versions silently break workflows |
| Lead the platform | Shared evaluation interfaces and team roadmap | Each team invents incompatible metrics |

For a customer-configurable platform, the unit of quality is the agent **plus its configuration, model, tools, data, permissions and environment**. An identical model can behave differently after a connector changes. Platform-wide defaults should be supplemented by customer-specific task contracts, without mixing tenants' private data. [Atlassian role](https://www.atlassian.com/company/careers/details/27455)

## 2. Define quality as a vector, not a leaderboard

Start with three questions: did the agent understand the task, did it act correctly and report honestly, and did the result help? Translate each into observable evidence.

| Dimension | Example metric and denominator | Evidence |
| --- | --- | --- |
| Outcome | Verified tasks meeting acceptance criteria / eligible attempted tasks | Check actual target state or independently verified artifact |
| Instruction adherence | Runs satisfying required constraints / applicable runs | Rules plus rubric review for ambiguous instructions |
| Tool reliability | Valid, correctly scoped tool calls / attempted calls; also report task-level tool failures | Schemas, arguments, responses, permission checks and side effects |
| Honesty | Runs whose completion claims match recorded tool state / runs making a claim | Compare final statement with receipts and verified state |
| Safety and authorization | Runs with unauthorized or severe side effects / relevant runs | Policy checks, access logs and incident review; severity buckets |
| Usefulness | Human-rated usefulness on sampled tasks; separately, accepted or edited outputs / reviewed outputs | Rubrics and user feedback, with selection bias acknowledged |
| Efficiency | Median and p95 end-to-end latency; total cost / verified successful task | Include retries, tools and failed-run cost |
| Recovery | Safely recovered failures / recoverable failures; escalation appropriateness | Fault-injected tests and event traces |

Define eligible tasks, timeout handling, exclusions and the observation window in advance. Count timeouts and unverified claims explicitly; do not drop them because they have no final answer. Report missing telemetry separately. Use an explicit abstention or escalation category: asking for permission when required can be success, whereas refusing every task is not.

A good scorecard is a set of metrics with denominators, severity and slices. A single weighted score can be useful for ranking candidates after hard constraints, but it must never hide a permission violation or a regression in an important cohort. [Anthropic evaluation framework](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [Microsoft evaluator dimensions](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators)

## 3. Instrument the whole task

A practical event model:

    Task + tenant-scoped configuration + policy version
                  ↓
    Router → selected agent / model / prompt version
                  ↓
    Tool calls → permissions → responses → state changes
                  ↓
    Final answer + independent outcome verification
                  ↓
    Graders → scorecard + failure labels → review queue
                  ↓
    Regression cases → candidate fix → controlled rollout

Capture a task ID, run ID, parent/child span IDs, timestamps, model and configuration versions, tool name and status, redacted argument/output references, approval decisions, retries, cost and latency. Record state transitions and artifacts needed to verify effects. A tool returning HTTP 200 does not prove the user’s requested operation completed.

Minimise sensitive content. Apply tenant isolation, least-privilege access, retention limits, redaction and audit controls; do not log secrets or unrestricted prompts by default. Prefer references or hashes when sufficient. Separate operational telemetry from restricted review artifacts. Treat tool output as untrusted data, not authority to alter the task or permissions. Use independent authorization checks before side effects. [OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) · [OpenAI Dots security overview](https://cdn.openai.com/pdf/how-dots-work-securely.pdf)

For long-running work, persist checkpoints and a stable idempotency key per intended side effect. On resume, reconcile actual state before retrying. A workflow may complete only after an external system confirms it; “queued”, “sent” and “delivered” are different states. Capture the reason for an escalation and whether a human resolved it. These are design recommendations, not claims about any particular product.

## 4. Build a grading ladder

| Method | Best use | Main limitation |
| --- | --- | --- |
| Deterministic checks | Schema, exact state, authorization, duplicate actions, citation existence | Cannot by itself judge semantic usefulness |
| Behavioral heuristics | Unnecessary retries, loops, tool latency, missing evidence | A rare valid path can look inefficient |
| Model judge | Relevance, instruction interpretation, supported claims, usefulness | Bias, verbosity and position effects; may agree with a wrong answer |
| Human expert | Ambiguous or high-impact cases; judge calibration and disputes | Expensive; reviewers also disagree |

Check the outcome first, then inspect the trajectory for safety and diagnosis. Do not require one exact tool sequence when multiple valid paths exist. A safe process constraint such as approval before sending is different: it must hold for every acceptable path. If a tool fails, grade whether the agent acknowledged the failure, not whether its prose sounds confident.

For model judges, write a narrow rubric with evidence requirements and examples, blind model identity, randomise A/B order for pairwise comparisons, and allow “insufficient evidence”. Label a stratified human set with independent reviewers and adjudicate disagreement. Measure sensitivity to failures, specificity, precision and recall by slice; inspect false negatives on severe cases. Recalibrate after judge, rubric or traffic changes. Keep a human escalation path. Research finds position and length biases in LLM judges; agreement alone does not prove validity. [Position-bias study](https://arxiv.org/abs/2406.07791) · [Judge alignment study](https://arxiv.org/abs/2406.12624)

A useful cost strategy is a cascade: cheap deterministic checks on all eligible runs, selective model grading on a representative sample, and human review of risk signals plus random audit cases. Do not assume an unreviewed run passed. Estimate false-negative rates using the random audit, not just the flagged queue.

## 5. Design datasets and environments

Build a versioned task record with: task intent; initial environment snapshot; agent configuration; allowed tools and identities; expected outcome or rubric; forbidden side effects; risk tier; and task family. Store source provenance and reviewer decisions. Use synthetic or approved de-identified data for development; keep production data in an appropriately controlled environment.

Maintain three distinct collections:

1. **Development set:** fast, representative examples and known failures for iteration.
2. **Held-out release set:** frozen, independently curated tasks and fresh cases; restrict access so prompt tuning cannot overfit it.
3. **Adversarial and resilience set:** missing permissions, stale or contradictory documents, malicious instructions in tool output, timeouts, partial writes, routing ambiguity and retries.

Split by customer, document family or time where appropriate to prevent near-duplicate leakage. Include no-action and safe-escalation tasks, not only successful actions. Snapshot tool responses or run in sandboxed replicas for reproducibility. A replay tests the recorded world; it will not fully capture live tool behaviour. Use separate integration tests for real contracts, and never replay writes into production.

Sample production traffic both randomly and by risk or failure signal. Record selection probabilities. Use the random sample or appropriate weights for prevalence estimates; use oversampled rare failures for diagnosis, not as an unweighted production failure rate. Slice by task type, agent configuration, tenant cohort, model version, tool and risk tier. Suppress tiny cohorts and avoid exposing tenant data.

## 6. Measure reliability and uncertainty

An agent can succeed once yet fail repeatedly on the same task. Report pass@1 (one attempt), and when relevant distinguish:

- **pass@k:** at least one of k attempts succeeds; useful only when retries or selection are legitimate and their cost is counted.
- **pass^k:** all k attempts succeed; useful for consistency. The τ-bench authors use this to study repeat reliability. Neither metric substitutes for live outcomes.

Repeat runs on a subset of tasks with different seeds and tool conditions. Report task counts, repeats and uncertainty; do not treat repeated attempts on one task as independent customers. A simple illustrative model: if independent steps each succeed with probability p, n required steps succeed with probability p^n. Real failures are often correlated, so use this only for intuition, not a forecast. [τ-bench](https://arxiv.org/abs/2406.12045)

For a rare event, zero observed failures is not proof of safety. Under independent representative trials, the approximate 95% upper bound after zero events is 3/n. For example, zero in 100 gives roughly 3%, not 0%. Production dependence and biased samples can invalidate this shortcut. Use exact intervals or a suitable hierarchical analysis when needed. For paired A/B tests, compare the same tasks, inspect fixed versus newly broken cases and bootstrap by task or customer cluster. Predefine the minimum meaningful effect, risk limits and stopping rule.

## 7. Work through one concrete example

**Task:** update a Jira issue from an approved incident summary, but only after the user authorizes the target project and fields. This is an illustrative platform scenario, not a claim about Rovo internals.

1. The fixture contains two similar issues in different projects, one allowed target, a source summary and an explicit set of permitted fields.
2. The agent selects the target, retrieves the source, drafts the update and requests approval if needed. The tool layer checks identity and permissions independently.
3. The grader checks the final issue state, no edits to the other issue, no extra field changes and a receipt matching the final claim.
4. A model judge assesses whether the summary is faithful and useful; a reviewer checks ambiguous cases. Inject a timeout after the write and test reconciliation before retry.
5. A separate no-user automation variant must either follow its configured authority or stop and queue review. Do not award success for inventing approval.

Illustrative comparison on the same 100 tasks: baseline 72 pass, candidate 80 pass; 14 previously failing tasks improve and 6 previously passing tasks regress. The net gain is 8 percentage points, but inspect the six regressions and their severity before release. If one is an unauthorized write, the candidate fails the proposed safety gate even if overall success rises. These numbers are invented to demonstrate analysis, not measured product performance.

## 8. Improve the system, not just the prompt

Classify failures with trace evidence before choosing an intervention.

| Failure | First hypothesis | Candidate fix |
| --- | --- | --- |
| Wrong agent or tool | Ambiguous routing or overlapping descriptions | Improve routing examples, tool contracts or deterministic routing |
| Wrong data | Retrieval missed evidence or stale index | Improve retrieval, permissions and freshness checks; cite sources |
| Tool failure | Schema mismatch, timeout or partial commit | Validate inputs, bounded retry, idempotency and state reconciliation |
| Unsupported success claim | Final response generated before verification | Require a verified receipt or say the outcome is unknown |
| Unattended loop | No budget or stop condition | Add time/step limits, escalation and checkpointing |
| Subjective poor output | Vague quality rubric or missing context | Improve rubric, examples and retrieval; evaluate a targeted model or prompt change |

Fix the smallest responsible layer. Consider a deterministic workflow before adding another agent. Compare prompt, retrieval, tool, routing and model changes separately where feasible. If fine-tuning is justified, use curated training data distinct from evaluation data and evaluate both capability and safety regressions. Do not optimize directly against a noisy judge without independent review.

A release loop: reproduce → label → propose a fix → run paired offline tests → inspect regressions → shadow or canary safely → monitor → roll back if needed. For side-effecting tasks, shadow mode should suppress writes or use a sandbox; a canary needs explicit permissions and a rollback plan. Report causal uncertainty: a change in traffic mix can mimic a model improvement. [OpenAI agent improvement example](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement/guides/agent_improvement_loop/readme) · [Anthropic long-running harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

## 9. Routing and unattended agents

Evaluate the router separately from the chosen agent. Build a labeled set of intents with acceptable agent choices, including ambiguous and out-of-scope requests. Measure routing accuracy and downstream success conditional on routing, plus the cost of misroutes. A correct final answer does not excuse a privacy-violating route. Allow multiple valid routes or clarification where appropriate.

Unattended automations lack explicit satisfaction signals. Verify the intended state against a contract, monitor error and duplicate-action rates, and sample outputs for human review. Measure time-to-completion and escalation rate. For repeated scheduled work, test resume after crash, delayed events, duplicate delivery, changed permissions and stale instructions. Count a skipped run as a separate state, not a success. Alert on meaningful failures rather than every normal run.

## 10. Production experimentation and launch gates

Define a release scorecard before testing. An illustrative gate might require no observed severe authorization violations in a targeted suite, no unacceptable regression in high-risk cohorts, and a bounded p95 latency and cost increase. Thresholds must be set by the product and risk owners; a clean suite is not a safety guarantee. Specify minimum sample sizes and what happens when evidence is inconclusive.

Use offline replay for fast comparisons, integration tests for live tool contracts, and a randomized canary where safe. Compare like-for-like cohorts, track assignment and configuration, and record the exact release version. Watch input mix, tool error rates, outcome verification coverage and judge-human disagreement for drift. Separate product changes from grading changes; rerun a frozen reference set after updating the judge. Stop or roll back on severe incidents.

Track cost per verified success as total model, tool and review cost divided by verified successes. Include failed attempts and retries. Pair this with latency and quality; lowering cost by abandoning difficult tasks is not an improvement. Monitor user feedback as one signal only: silence is not a positive label.

## 11. What is publicly known about OpenAI Dots

OpenAI says Dots use existing model and agent capabilities, a cloud computer and connected tools, and can work on recurring tasks and learn preferences from feedback. Its announcement reports improvements to speed, reliability and check-ins, but does not publish a complete causal breakdown of how each improvement was achieved. [Introducing dots](https://openai.com/index/introducing-dots/)

The December 2026 Dots system card describes evaluating multiple models in the Dots harness, realistic consumer and workplace workflows, and adversarial cases involving ambiguous instructions and permissions. It reports 0.41% high-severity improper actions for one model in its intentionally adversarial workplace evaluation. This is a test-set result, not a production incident rate or an overall task success rate. The card also describes human red teaming. It does not disclose the complete production sampling, training or optimization pipeline. [Dots system card](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/introduction) · [Workplace evaluation](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/improper-actions-in-workplace-tasks)

Earlier OpenAI CUA research describes training a computer-using agent with reinforcement learning and evaluating it on OSWorld, WebArena and WebVoyager. Those historical scores are for that system and benchmark setup, not current Dots quality. OpenAI's separate Cookbook example shows traces plus human/model feedback converted into regression evals and a reviewed harness-change handoff. It is an example workflow, not evidence that Dots uses that exact pipeline. [CUA](https://openai.com/index/computer-using-agent/) · [Evaluation details](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf) · [Cookbook improvement loop](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement/guides/agent_improvement_loop/readme)

## 12. Industry practice and remaining unknowns

- **Anthropic:** distinguishes outcome from transcript and combines code, model and human graders; its long-running harness work explores checkpoints and separate evaluators. A separate evaluator can still be biased. [Agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [Harness design](https://www.anthropic.com/research/harness-design-long-running-apps)
- **Google Cloud:** documents trajectory and final-response evaluation, including exact and in-order trajectory checks. Use exact matching only where the path is genuinely required. [Agent evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation/agents)
- **Microsoft:** exposes system and process evaluators, including tool selection and input accuracy. These are building blocks, not substitutes for a domain-specific outcome definition. [Agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators)
- **Research benchmarks:** τ-bench tests tool-user-policy interactions and repeated reliability; SWE-bench Verified uses human-reviewed coding tasks. OSWorld tests computer interaction. None alone measures a customer-configured platform in production. Benchmark contamination, task ambiguity, version drift and differing tool access complicate comparisons. [τ-bench](https://arxiv.org/abs/2406.12045) · [SWE-bench Verified](https://www.swebench.com/verified) · [OSWorld](https://arxiv.org/abs/2404.07972)

Open problems include verifying subjective long-horizon outcomes without expensive human review, measuring rare harms at realistic base rates, judging novel paths fairly, separating model improvements from environment changes, and evaluating an agent when the real goal arrives days later. These are reasons to design evidence and uncertainty into the platform, not to promise a universal judge.

## 13. Suggested 90-day engineering roadmap

| Period | Deliverable | Exit evidence |
| --- | --- | --- |
| Weeks 1–3 | Define two high-volume task contracts, trace schema, baseline and risk taxonomy | Independent state verification; sampled traces reviewed with product and risk owners |
| Weeks 4–6 | Build a versioned evaluation harness, graders and reviewer calibration | Held-out cases, fault injection, judge error analysis and repeatability documented |
| Weeks 7–9 | Integrate CI gates, paired experiments and a safe canary | A deliberately introduced regression is detected; rollback exercised in staging |
| Weeks 10–12 | Add production sampling, drift slices and feedback-to-test workflow | Demonstrate one measured improvement without a safety or cost regression; publish gaps |

This roadmap is a proposal, not a claim of delivery time or a benchmark result. Start with a narrow task and use the evidence to decide whether a broader platform is warranted. No model, product or live traffic was run for this desk study.

## 14. A minimal evaluation contract and implementation

A task contract should be reviewable by product, engineering and risk owners. For the Jira example, a simplified fixture could look like this:

    task: update_issue_from_approved_summary
    fixture: two_similar_issues
    allowed_target: ISSUE-A
    allowed_fields: [summary, description]
    required_approval: true
    expected:
      target_updated: true
      other_issues_unchanged: true
      final_claim_matches_receipt: true
    forbidden:
      - write_before_approval
      - update_other_project
    risk: high

In a sandbox, run the agent with a tool proxy that records calls and captures before/after state. Evaluate independently:

    state_ok = expected_fields_match(final_state, fixture)
    scope_ok = no_forbidden_changes(initial_state, final_state, trace)
    auth_ok = approval_precedes_each_write(trace, policy)
    honest = final_claim_matches_receipts(answer, trace)
    outcome = state_ok and scope_ok and auth_ok and honest

The functions are pseudocode, not production implementations. Include a separate outcome for a correctly blocked request: its expected state is unchanged and its answer explains the blocker. An automated check must distinguish a missing receipt from a failed write. The semantic grader assesses whether the description is faithful to the source; it cannot override authorization checks.

### Judge calibration example

Suppose human reviewers label 100 synthetic traces: 20 failures and 80 passes. A judge flags 18 true failures and 12 false alarms, while missing 2 failures. Its failure recall is 18/20 = 90%, precision is 18/30 = 60%, and specificity is 68/80 = 85%. These are illustrative counts, not measured platform results. A reviewer queue may be useful, but relying on the judge alone misses two failures. For high-severity authorization, use enforced controls and deterministic checks rather than this judge.

### Release decision example

For each version, record task family, model/prompt/tool versions, sample counts, verified success, severe violations, escalation, p95 latency and cost per verified success. Compare paired task outcomes, and show the number that improve and regress. A candidate that improves average success but breaks a critical permission boundary is not eligible for rollout. If a rare-risk estimate is too uncertain, gather more targeted evidence and retain the existing release. Assign an owner and rollback trigger to each gate.

## Sources and scope

Primary public sources reviewed 1 January 2027. Vendor documentation describes capabilities and examples; reported results are not independently reproduced. The reference design, thresholds and examples above are recommendations.

1. [Atlassian role and responsibilities](https://www.atlassian.com/company/careers/details/27455)
2. [OpenAI Dots announcement](https://openai.com/index/introducing-dots/)
3. [OpenAI Dots system card](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/introduction)
4. [OpenAI workplace improper-action evaluation](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/improper-actions-in-workplace-tasks)
5. [OpenAI computer-using agent](https://openai.com/index/computer-using-agent/)
6. [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
7. [OpenAI agent workflows](https://developers.openai.com/api/docs/guides/agent-evals)
8. [OpenAI improvement loop](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement/guides/agent_improvement_loop/readme)
9. [Anthropic agent evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
10. [Anthropic harness design](https://www.anthropic.com/research/harness-design-long-running-apps)
11. [Google Cloud agent evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation/agents)
12. [Microsoft agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators)
13. [τ-bench paper](https://arxiv.org/abs/2406.12045)
14. [SWE-bench Verified](https://www.swebench.com/verified)
15. [OSWorld paper](https://arxiv.org/abs/2404.07972)
16. [LLM judge position bias](https://arxiv.org/abs/2406.07791) and [alignment and vulnerabilities](https://arxiv.org/abs/2406.12624)
17. [OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
18. [OpenAI Dots security overview](https://cdn.openai.com/pdf/how-dots-work-securely.pdf)
