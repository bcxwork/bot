# Special interests | Baseline, 1 January 2027

## Executive take

The three watches address different layers: robots acting in the physical world, hosted or self-hosted assistants acting over time, and frameworks used to build agent applications. They overlap in planning and tools, but a model, a durable runtime and a finished product are not interchangeable.

This baseline reviews selected public primary sources. It is not a hands-on benchmark, a complete release audit or a claim of commercial traction. Some sources are older background rather than news this week.

## AI robotics

### What is changing

Physical Intelligence's [π1 announcement, 16 December 2026](https://www.pi.website/blog/pi1) describes training with robot actions alongside vision and language. Its team measures progress across diverse instructions and task duration in its own evaluation. That is more informative than a single demo, but the results are not an independent test of deployment reliability.

[Gemini Robotics 1.5](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world/) describes a vision-language-action model for motor commands and a separate embodied reasoning model for planning and tool use. [NVIDIA's GR00T workflow](https://developer.nvidia.com/blog/develop-humanoid-robot-policies-end-to-end-with-nvidia-isaac-gr00t/) links data collection, simulation, training and deployment. The integration layer matters as much as the model name.

### China lens

[AGIBOT](https://www.agibot.com/news/newsroom/post-131) proposed Worken to measure productive robot work and describes a data–model–robot feedback loop. [Unitree's G1](https://www.unitree.com/g1/) is a hardware platform with development documentation. [ByteDance SeedWorld](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) describes controllable simulated worlds; that is not evidence of a robot working safely in a factory.

### What to verify next

Compare success on unseen tasks and sites, human interventions per hour, throughput, downtime and cost per successful task. Ask whether the video is teleoperated, simulated or autonomous and whether a customer independently reports sustained use. [DROID](https://droid-dataset.github.io/) and [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment) are useful research references for data diversity, not guarantees of transfer between robots.

## Always-on assistants

### Product and infrastructure are different

- [OpenAI Dots](https://openai.com/business/dots/) describes proactive agents with organisation-controlled app access and approval review. Public product descriptions do not establish the exact internal architecture.
- [Grok Bot's getting-started guide](https://learn.grok.com/courses/getting-started-with-grok-bot-in-5-steps) describes scheduled and event-triggered cloud routines. Its page was accessible through search excerpts, but the full page required JavaScript. The [Grok model API](https://docs.grok.com/developers/model-capabilities/text/generate-text) separately documents stateful responses; conversation state alone does not create a scheduler.
- [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) describes a personal agent in a dedicated virtual machine. [Meta's Australian announcement](https://about.fb.com/news/2026/11/muse-is-now-available-in-australia/) describes local availability and integrations; check actual account access rather than assuming every feature is enabled.
- [OpenClaw](https://github.com/openclaw/openclaw) exposes a self-hosted gateway and channels, with [automations](https://docs.openclaw.ai/automation/cron-jobs), [memory](https://docs.openclaw.ai/concepts/memory) and [security guidance](https://docs.openclaw.ai/gateway/security). [Kimi Claw](https://www.kimi.com/en/help/kimi-claw/overview) describes cloud, desktop and Android deployment options for an OpenClaw-based assistant. Hosting, cost and data retention differ by mode.

### Architecture to test

A practical design separates an event/schedule trigger, durable task state, a model/tool loop, a permissions and approval layer, and delivery plus audit logs. Store user preferences separately from execution checkpoints. Make retries idempotent, limit tool access and test revocation. A stored conversation is not a durable job; a durable job is not proof of correct decisions.

Run the same benign recurring task across candidates: interrupt it mid-run, retry a tool action, revoke access and inspect whether the output and audit trail remain correct. Verify actual delivery separately from the scheduler accepting a job.

## Open-source agent platforms

These tools solve different problems; evaluate the layer before choosing a framework.

| Project | Useful layer | Boundary to check |
| --- | --- | --- |
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | Explicit state graphs, streaming and human-in-the-loop flows | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) needs an appropriate checkpointer/store; application side effects need retry discipline |
| [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/) | Agent abstractions, sessions, middleware and workflows | Check language/provider feature parity and production hosting choices |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) | Tools, handoffs, sessions and agent runs | SDK sessions are not a complete scheduler, permissions service or hosted Dot |
| [Pydantic AI](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/) | Typed Python agents and durable-execution integrations | Select and operate a persistence backend; validate tool retry behaviour |
| [Temporal](https://docs.temporal.io/ai) | Durable workflow execution and recovery across failures or waits | Complementary execution infrastructure, not itself a model or a complete assistant |
| [OpenHands](https://github.com/OpenHands/OpenHands) | Coding-agent development and execution environment | Focused on software tasks; validate sandbox and repository access boundaries |
| [Dify](https://github.com/langgenius/dify) | Visual agent and retrieval workflows, self-hosting options | Review the [licence](https://github.com/langgenius/dify/blob/main/LICENSE) for the intended deployment and redistribution |

### Recommended first comparison

For a persistent assistant prototype, start with a small stateful workflow in LangGraph or the OpenAI Agents SDK, then evaluate Temporal if durable multi-day execution is required. Compare against OpenClaw when the goal is a ready-to-run personal assistant rather than a new platform. This is a design recommendation, not a benchmark result.

Use one task that waits for approval, resumes after a crash and sends a single test notification. Measure duplicate side effects, recovery time, audit completeness, cost per successful run and the ability to revoke access. Test with synthetic data before connecting real accounts.

## Next checks and limits

1. Robotics: watch for independently described real-world operating hours and interventions, not just more videos.
2. Assistants: compare trigger types, retention and permission changes across Dots, Grok Bot, Muse, OpenClaw and Kimi Claw.
3. Platforms: compare release notes and licence changes; run a repeatable failure-and-resume test before recommending a runtime.

No code, robot or paid product was run in this baseline. Sources describe their own capabilities; actual availability, costs and reliability depend on deployment and account. The next weekly scan should report changes against this baseline and flag inaccessible sources.
