# Open-source agent platforms

Status: active watch  
Cadence: weekly through Tech Intelligence  
Baseline checked: 2027-01-01

## Scope

Track source-available or open-source agent SDKs, orchestration runtimes, coding agents and self-hostable application platforms. Record the exact layer, licence and deployment boundary rather than comparing every project as a complete product.

## Questions

- How are state, checkpoints, long-running work, retries and human approvals implemented?
- Which components are self-hostable? What still depends on a hosted service or model provider?
- How are tool permissions, isolation, tracing, evaluation and cost controlled?
- Can a workflow resume after a crash without repeating a side effect? What must the application implement?

## Primary sources

- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) and [persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/) and [repository](https://github.com/microsoft/agent-framework)
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) and [sessions](https://openai.github.io/openai-agents-python/sessions/)
- [Pydantic AI durable execution](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/) and [repository](https://github.com/pydantic/pydantic-ai)
- [Temporal durable AI](https://docs.temporal.io/ai) and [server](https://github.com/temporalio/temporal) as an execution layer, not a model
- [OpenHands](https://github.com/OpenHands/OpenHands) for coding-agent runtime; [Dify](https://github.com/langgenius/dify) for visual application workflows. Review [Dify's licence](https://github.com/langgenius/dify/blob/main/LICENSE) before redistribution or embedding.

## Review threshold

Track significant release notes, breaking changes, checkpoint/retry semantics, licensing, deployment and security. Prefer reproducible examples over stars or marketing. Compare on the same workflow and failure scenarios.

[Baseline findings](../../results/2027-01-01-techintelligence-special-interests/result.md#open-source-agent-platforms)
