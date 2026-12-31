# Tech Intelligence

Status: active
Project: techintelligence
Created: 2026-12-31
Updated: 2026-12-31

## Workspace

The canonical project is [projects/techintelligence](https://github.com/bcxwork/bot/tree/main/projects/techintelligence) in `bcxwork/bot`. Read the source register and prior results here, and write all new public-safe results to this project’s `results/` directory. Do not use a private repository as the task workspace.

## Objective

Collect and synthesize the week's most consequential technical news in AI, infrastructure and startup ideas.

## Weekly procedure

1. Scan all official frontier AI lab blog/research indexes in [the source register](../context/frontier-labs.md). Review every new post since the last successful scan (normally seven days), following relevant posts to primary text. Log checked labs, new/relevant post counts, no-update results and access gaps; use official release histories as fallback. Expand the register when new frontier labs emerge.
2. Search the preceding seven days of other primary sources: model and research labs, cloud and infrastructure providers, open-source release notes, engineering write-ups and credible startup announcements. Check publication and event dates separately.
3. Rank 5–8 developments by practical impact across platform engineering, cloud-native systems, AI agents and leadership. Include links, dates, what changed, why it matters and caveats. Include a compact lab-scan coverage appendix, even for labs with no new posts or inaccessible channels. Prefer real deployments, benchmarks and technical detail over marketing. Label older context explicitly.
4. Extract 2–3 business hypotheses from the evidence. Specify buyer, problem, proposed offer, existing alternatives or uncertainties, and a low-cost validation step. Do not present hypotheses as proven demand.
5. Compare against prior results, deduplicate, and give 1–3 recommended actions. If the week is quiet, report fewer strong items rather than padding.
6. Save an immutable result and metadata together under `results/YYYY-MM-DD-techintelligence/` using the UTC date. Use a new suffix if the run ID already exists. Verify the destination repository is writable and review all output for public suitability before committing. If publishing fails, report the blocker in the briefing.
7. Send a short briefing with the report link in the requesting conversation. Do not publish confidential information or contact anyone externally.

## Schedule

Weekly, via the configured scheduler.
