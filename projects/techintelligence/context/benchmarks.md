# Independent AI benchmarks

## Artificial Analysis

- [Model and provider comparisons](https://artificialanalysis.ai/): independent model quality, API speed, latency and pricing comparisons.
- [Intelligence Index methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) and [benchmarking methodology](https://artificialanalysis.ai/methodology/): inspect task mix, scoring, test setup and cost definitions.
- [Progress Index methodology](https://artificialanalysis.ai/methodology/progress-index/): use only when its different cross-version estimation method is relevant.

## Collection guidance

Check for material changes since the last successful weekly scan. Record the model/version, reasoning effort, benchmark/index version, date checked and relevant task-level scores. Compare matching settings; do not compare scores across different index versions as if directly equivalent. For cost and latency, record endpoint, workload, pricing assumptions and measurement window where available. Check primary model releases and papers for context. Treat aggregate rankings as a starting point, not proof of reliability on a specific production task. Report missing or inaccessible data rather than guessing.

## Methodology deep dive

[How AA benchmarks are designed and interpreted](../results/2027-01-01-artificial-analysis-benchmarks/result.md) explains the v5.1.1 components, scoring and limitations.

[Benchmark evidence audit](../results/2027-01-01-benchmark-evidence-audit/result.md) covers all 18 rows of the Grok 5 launch comparison, including scoring and contamination risks.
