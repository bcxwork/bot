# Tech Intelligence

Status: active
Project: techintelligence
Created: 2026-12-31
Updated: 2027-01-01

## Workspace

The canonical project is [projects/techintelligence](https://github.com/bcxwork/bot/tree/main/projects/techintelligence) in `bcxwork/bot`. Read the source register and prior results here, and write all new public-safe results to this project’s `results/` directory. Do not use a private repository as the task workspace.

## Objective

Collect and synthesize the week's most consequential technical news in AI, infrastructure and startup ideas.

## Weekly procedure

1. Read the [source index](../context/sources.md). Scan official [frontier labs](../context/frontier-labs.md) and [research institutes](../context/research-institutes.md), following relevant new posts to primary papers and model cards. Use official fallbacks and record inaccessible channels.
2. Scan [engineering blogs](../context/engineering-blogs.md), [platform documentation](../context/platform-docs.md), [AI researcher writing](../context/researcher-blogs.md) and [technical blogs](../context/technical-blogs.md). Check dated entries and release notes; use undated guides as context only.
3. Scan [curated AI news](../context/curated-ai-news.md) for leads and the research analysis in the researcher register for dated technical context. Follow stories to original evidence and note access gaps. Sample [Hacker News](../context/hacker-news.md) Top, Show and Ask (up to 30/20/20), deduplicate and follow relevant stories to original evidence. Search the preceding seven days of other primary sources: model and research labs, cloud and infrastructure providers, open-source release notes, engineering write-ups and credible startup announcements. Check publication and event dates separately.
4. Rank 5–8 developments by practical impact across platform engineering, cloud-native systems, AI agents and leadership. Include links, dates, what changed, why it matters and caveats. Include a compact coverage appendix by source category, with actual counts, no-update results and inaccessible channels. Prefer real deployments, benchmarks and technical detail over marketing. Label older context explicitly.
5. Extract 2–3 business hypotheses from the evidence. Specify buyer, problem, proposed offer, existing alternatives or uncertainties, and a low-cost validation step. Do not present hypotheses as proven demand.
6. Compare against prior results, deduplicate, and give 1–3 recommended actions. If the week is quiet, report fewer strong items rather than padding.
7. Save an immutable result and metadata together under `results/YYYY-MM-DD-techintelligence/` using the UTC date. Use a new suffix if the run ID already exists. Verify the destination repository is writable and review all output for public suitability before committing. If publishing fails, report the blocker in the briefing.
8. Send a short briefing with the report link in the requesting conversation. Do not publish confidential information or contact anyone externally.

## Schedule

Weekly, via the configured scheduler.
