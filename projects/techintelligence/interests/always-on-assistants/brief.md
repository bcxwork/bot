# Always-on assistants

Status: active watch  
Cadence: weekly through Tech Intelligence  
Baseline checked: 2027-01-01

## Scope

Track personal or enterprise agents that maintain goals and state across conversations, run scheduled or event-triggered work, and communicate results without a new prompt. Distinguish a hosted product, a model API, an SDK and a self-hosted assistant. Always-on does not mean the model continuously computes.

## Questions

- What triggers execution: a clock, webhook, periodic check or explicit user request?
- What state persists, who can inspect or delete it, and how are retries and duplicate side effects handled?
- Which credentials and tools can the agent use? Where are approval gates, isolation, audit logs and revocation?
- What are delivery channels, runtime ownership, operating costs and evidence of actual reliability?

## Primary sources

- [OpenAI Dots](https://openai.com/business/dots/) and [product help](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- [Grok Bot getting started](https://learn.grok.com/courses/getting-started-with-grok-bot-in-5-steps) and [Grok API state](https://docs.grok.com/developers/model-capabilities/text/generate-text)
- [Meta Muse announcement](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) and [Australia availability announcement](https://about.fb.com/news/2026/11/muse-is-now-available-in-australia/)
- [OpenClaw](https://github.com/openclaw/openclaw), [automation docs](https://docs.openclaw.ai/automation/cron-jobs), [memory](https://docs.openclaw.ai/concepts/memory), [security](https://docs.openclaw.ai/gateway/security)
- [Kimi Claw](https://www.kimi.com/en/help/kimi-claw/overview) for a China-side hosted/self-hosted comparison

## Review threshold

Report new triggers, permission or isolation controls, retention changes, reliability evidence or pricing changes. Separate published capability descriptions from independently tested outcomes. Never infer a proprietary product's internal architecture from marketing.

[Baseline findings](../../results/2027-01-01-techintelligence-special-interests/result.md#always-on-assistants)
