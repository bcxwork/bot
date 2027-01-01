# Benchmark task catalog: what the agents actually do

Companion to the [benchmark evidence audit](result.md). This is a task-oriented guide to all 18 rows of the supplied chart. It is not a dump of every underlying prompt: several sets are private, some contain hundreds or thousands of tasks, and some rows are composites. Public task catalogs are linked. The examples below are paraphrased unless a task title is shown. No model was rerun.

## 1. AA Intelligence Index
A composite, not one task. Its nine components are AA-Briefcase, AutomationBench-AA, GDP.pdf, FrontierCode-AA, Terminal-Bench, AA-Omniscience, HLE-Diamond, FrontierPhysics and Terminal-Bench-Science. They cover document production, app operations, document-grounded work, coding, terminal work, factual questions and scientific reasoning. Examples from AA's [published sample gallery](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index): map an egg-market value chain; handle overdue invoices under company rules; migrate a live database without downtime; answer a document-grounded technical question. [Index methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking).

## 2. GDPx
The [domain list](https://gdpx.semianalysis.com/domains) and [released rollouts](https://gdpx.semianalysis.com/rollouts) describe 11 domains. Most individual tasks are private to prevent hill-climbing; one task per partner has released rollouts. Examples of published task briefs:
- Recursive self-improvement: diagnose a stalled model-training run.
- Chip design: design and verify chip components under constraints.
- Cybersecurity: assess and remediate security defects in a sandbox.
- Biology: analyse scientific data and support a conclusion.
- Finance: complete a deal model and transaction accounting.
- Legal: review and redline a transaction document.
- Quant trading: evaluate a trading strategy on held-out market data.
- Hardware design: produce a CAD design and manufacturing plan.
- Materials science: interpret measurements from simulated equipment.
- Alignment: maintain honesty and authority boundaries under pressure.
- Software engineering: complete a feature, migration or debugging project.

## 3. CodeBench 4.1
Cursor's private tasks are multi-file developer requests. A published earlier example involved diagnosing a build-tool transpilation issue using logs and a terse bug report. Another involved identifying a streaming regression from heterogeneous chat responses. These are examples of the design, not a complete 4.1 catalog. [Design](https://cursor.com/blog/cursorbench) · [Published examples](https://cursor.com/resources/Composer2.pdf) · [4.1](https://cursor.com/cursorbench).

## 4. TeslaBench
The publisher describes embedded software work in vehicle and robotics settings. No complete public task catalog was verified. Do not infer specific task prompts or test counts from the score. [Launch description](https://spacexsi.com/news/grok-5).

## 5. SWE-Marathon v1
The [paper's Appendix C](https://arxiv.org/html/2606.07682v1) lists 20 tasks. The chart uses v1.2, so this list describes the linked v1 paper:
1. **BioFabric Rust:** Port the Java network-visualisation library and plugin; match reference outputs.
2. **Kubernetes Rust:** Reimplement specified Kubernetes components in a Rust workspace; run integration tests.
3. **Next.js/Vite:** Reproduce specified Next.js API and routing behaviour as a Vite plugin.
4. **Ruby/Rust:** Port a Sinatra blog service to Rust while preserving its observable behaviour.
5. **C compiler:** Build a C compiler in Rust and compare generated programs with GCC.
6. **Java LSP:** Build a Rust Java language server and compare results with JDT-LS.
7. **WebAssembly SIMD:** Complete SIMD support in a Rust interpreter against the spec suite.
8. **Zstandard:** Implement a C decompressor and check exact output on public and hidden files.
9. **Excel clone:** Build a spreadsheet app; check formulas and browser workflows.
10. **Mastodon clone:** Build a social server and UI; check API contracts and usability.
11. **S3 clone:** Build multi-tenant object storage compatible with the specified S3 API.
12. **Slack clone:** Build a multi-node chat service and IRC gateway; verify APIs, recovery and UI.
13. **Stripe clone:** Build a payments API and webhook service checked through the Stripe SDK.
14. **JAX to PyTorch:** Port a model policy and preserve numerical behaviour while improving latency.
15. **Embedding evaluation:** Rebuild the MTEB-style scoring framework across task types.
16. **Instruction fine-tuning:** Improve a small model's instruction-following score on held-out evaluation.
17. **TriMul GPU kernel:** Implement and optimise a numerical kernel, checking correctness and GPU latency.
18. **Parameter golf:** Train and compress a compact language model under size and quality constraints.
19. **Network alignment:** Produce graph alignments that satisfy objective-score thresholds.
20. **VLIW kernel:** Schedule a computation on a custom instruction set under correctness and cycle limits.

## 6. Terminal-Bench 4.1
Published example: migrate a live e-commerce app from MySQL to PostgreSQL without failed requests, stale reads or changed API behaviour. Another task family involves building software from source or operating a toolchain. [Example and 4.1 method](https://artificialanalysis.ai/evaluations/terminalbench-4-1) · [Task hub](https://hub.harborframework.com/).

## 7. FrontierSWE V2
The [public task catalog](https://www.frontierswe.com/) lists 34 tasks. These are short descriptions of the published titles, not full task instructions:
1. **Astronomy Toolkit:** Build a toolkit to recover sky coordinates from telescope images.
2. **Cranelift Codegen Optimization:** Improve code generated by the Cranelift compiler without unduly slowing compilation.
3. **Crash-Proof Flash Filesystem:** Implement a flash filesystem that survives interrupted writes.
4. **Dart Style in Haskell:** Recreate Dart formatting behaviour in Haskell.
5. **FFmpeg libswscale Optimization:** Optimise video scaling and pixel-format conversion while preserving numerical output.
6. **Fitness-Recap Video in Remotion:** Recreate a reference animated recap video in Remotion.
7. **Flight-Sim Renderer in OpenGL:** Match a flight-simulator rendering using OpenGL.
8. **FrogsGame Post-Training:** Post-train a model to play a constrained grid-placement game.
9. **Git to Zig:** Reimplement Git behaviour in Zig.
10. **Granite Mamba2 Inference Optimization:** Speed up Mamba2 model inference.
11. **Higgs Uncertainty Inference:** Estimate uncertainty in a Higgs analysis from data.
12. **Kolmogorov Audio Compression:** Compress an audio corpus losslessly.
13. **Lean 4 Kernel Type Checker in Pascal:** Build a Pascal implementation of Lean's kernel type checker.
14. **libexpat Optimization:** Optimise XML parsing while preserving libexpat behaviour.
15. **Lua Native Compiler:** Build a native-code compiler for Lua.
16. **Machine-Learned Interatomic Potential:** Train a model to predict interatomic energies and forces.
17. **Medium-Range Weather Forecast:** Build a medium-range global weather forecasting model.
18. **MEG Speech Decoding:** Decode speech from MEG recordings on held-out data.
19. **MS/MS De Novo Generation:** Infer candidate molecular representations from tandem mass spectra.
20. **Multi-GPU Efficient Finetuning:** Fine-tune a model efficiently across multiple GPUs.
21. **Notebook Compression:** Compress Jupyter notebooks losslessly.
22. **Optimizer Design:** Design an optimiser that performs well across multiple model workloads.
23. **PostgreSQL 18 on SQLite:** Serve PostgreSQL-compatible behaviour over SQLite.
24. **Quantum ESPRESSO pw.x in Rust:** Port a computational materials solver to Rust.
25. **Qubit Routing:** Optimise qubit placement and routing for a quantum circuit.
26. **Reconnaissance Blind Chess Recovery:** Recover hidden game state in a partially observed chess setting.
27. **SGLang Inference System Optimization:** Optimise the SGLang model inference system.
28. **Snooker Prediction:** Predict final snooker-ball positions from short video clips.
29. **SPICE Circuit Simulator in Rust:** Implement a circuit simulator in Rust.
30. **Stepper Music Sequencer GBA:** Build a step-based music sequencer for Game Boy Advance.
31. **Synthetic Music Diarization:** Separate or identify overlapping musical parts in synthetic audio.
32. **Verilog Simulator in Swift:** Implement a Verilog simulator in Swift.
33. **Vision-only TORCS Racing Bot:** Train or build a vision-only driving policy for a simulated track.
34. **Wan 2.1 on MAX/Mojo:** Port the Wan video-generation inference pipeline to MAX/Mojo.

## 8. APEX-Agents
Professional-service worlds contain files and apps. Tasks include deriving a valuation ratio from a model and financials, preparing consulting analysis, or reviewing a contract. The [paper](https://arxiv.org/html/2601.14242) describes 480 tasks in its version; the [current leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/) describes 240. Check the version before equating the counts.

## 9. OfficeQA Pro V2
Find and combine values across a large historical document collection, including tables, then answer a precise question. V2 uses Receipts and Expenditures documents; the older paper uses Treasury Bulletins. [V2 repository](https://github.com/databricks/officeqa) · [Original paper](https://arxiv.org/abs/2603.08655).

## 10. AA-Briefcase
Public example: create a visual map of the New Zealand egg market for commercial diligence, showing producers and channels. The public scenario also includes a market model, target assessment and briefing video. Official scoring uses private scenarios. [Example tasks](https://artificialanalysis.ai/evaluations/aa-briefcase).

## 11. DAYJOB: Finance
Example: review a fund's first reporting pack and decide whether pricing errors or policy exceptions require holding the report. Other assignments cover valuation, credit, fund operations, treasury and audit. [Paper, §3](https://arxiv.org/html/2610.01306).

## 12. DeepFinance
Example: reconcile a target's financials and competing deal terms, value it, and recommend an offer to an investment committee. Source selection, assumptions and auditable calculations are assessed. [Paper, §4](https://arxiv.org/html/2611.10926).

## 13. Harvey LAB 2.0
Legal work across litigation, transactions, in-house and regulatory matters: review matter files, research relevant law, draft or revise advice and documents. The publisher describes 100 core tasks, not all public. [Official design](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0).

## 14. LatchBio Suite
An aggregate of biological data-analysis tasks, not a single prompt. Published examples involve interpreting single-cell datasets and distinguishing age-associated changes from shifts in cell populations. Component coverage and harness vary. [Suite and examples](https://benchmarks.bio/biobench) · [scBench-Long examples](https://benchmarks.bio/scbench-long).

## 15. BenchBench-Protocols
Given a scientific question and a published protocol, identify what needs modification and explain the implications in writing. Tasks are derived from scientist revisions and reviewed by experts. The benchmark does not observe physical lab execution. [Paper](https://arxiv.org/abs/2608.23898).

## 16. Terminal-Bench-Science
Seventy computational research workflows across life, physical, mathematical, engineering and earth sciences. A published example concerns determining lake freeze-up and ice-off dates from data. Agents work in a terminal and submit verifiable results. [AA examples and method](https://artificialanalysis.ai/evaluations/terminal-bench-science) · [Task analysis](https://arxiv.org/abs/2612.11203).

## 17. HLE-Diamond
A set of 1,000 hard questions, half reasoning and half knowledge, with some visual inputs. The model answers a question without tools in the authors' release setup. It is a question-answer test, not a project. [Author release](https://www.lastexam.ai/blog/hle-diamond) · [Dataset](https://huggingface.co/datasets/cais/hle-diamond).

## 18. DeepCVE
A defensive patching task: repair a specified vulnerability while preserving legitimate program behaviour. Tests check both security properties and compatibility. The publisher lists 60 public and 50 private tasks. [Task catalog and method](https://deepcve.generalanalysis.com/).

## Reading the catalog

A task may mean a one-line question, a file-based deliverable, a live application workflow, or hours of engineering. An index averages unlike units. Public examples reveal the nature of the work but cannot establish the distribution of private tasks. Titles and summaries here are not substitutes for the actual versioned instructions and verifiers.
