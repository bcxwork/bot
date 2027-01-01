# Frontier AI lab source register

Review every listed lab's first-party blog/research news index on each weekly run. Check all posts published since the previous successful scan (normally seven days), including technical papers linked from posts. Record coverage even when a lab has no relevant updates. Expand this register when new frontier labs or new official publication channels emerge; it is a starting universe, not a claim that every lab is known.

## Core sources

| Lab | Official publication channels |
| --- | --- |
| OpenAI | https://openai.com/news/research/ and https://openai.com/news/ |
| Anthropic | https://www.anthropic.com/research and https://www.anthropic.com/news |
| Google DeepMind | https://deepmind.google/blog/ |
| Google Research | https://research.google/blog/ |
| Meta AI / FAIR | https://ai.meta.com/blog/ |
| xAI / SpaceX Super Intelligence | https://x.ai/news (follow official redirect if renamed) |
| Mistral AI | https://mistral.ai/news/ |
| DeepSeek | https://www.deepseek.com/en/news/ and https://api-docs.deepseek.com/updates/ |
| Alibaba Qwen | https://qwen.ai/blog and https://github.com/QwenLM (official release notes if blog is unreadable) |
| Moonshot AI / Kimi | https://www.kimi.com/blog/ |
| ByteDance Seed | https://seed.bytedance.com/en/ |
| MiniMax | https://www.minimax.io/news |
| Zhipu / Z.ai | https://github.com/zai-org (official model releases; locate current official blog when available) |
| Cohere / Cohere Labs | https://cohere.com/research |
| Allen Institute for AI (Ai2) | https://allenai.org/research |
| Thinking Machines Lab | https://thinkingmachines.ai/blog/ |
| Tencent Hunyuan | https://github.com/Tencent-Hunyuan (official repositories and release notes; check actual release/paper dates) |
| Baidu ERNIE | https://ernie.baidu.com/research/ (dated research and product index) |
| Amazon Nova | https://docs.aws.amazon.com/nova/latest/nova2-userguide/doc-history.html and https://aws.amazon.com/about-aws/whats-new/ filtered to Nova model changes; legacy history: https://docs.aws.amazon.com/nova/latest/userguide/doc-history.html |

## Adjacent research sources

Also check relevant platform research from Microsoft Research (https://www.microsoft.com/en-us/research/blog/) and NVIDIA Research (https://research.nvidia.com/), especially inference, training systems and developer tooling. Add other important labs as discovered.

## Scan rules

- Inspect the official index, feed or official release history, not just search headlines. Follow each new relevant post to its primary text. Search official domains and repositories as fallback for unreadable indexes; record a blocked or partial scan honestly.
- Track lab, checked channel, date range, number of new posts found, relevant posts reviewed, and failures in the weekly result. Distinguish “no new posts” from “could not verify.”
- Rank by practical impact, not publicity. Cover material model releases, agents, evaluation, inference economics, open weights, safety and infrastructure. Attribute benchmarks to the lab and distinguish preview from general availability. Include links and publication/event dates.
- Surface the most consequential findings in the main brief; mention other relevant posts in a compact lab scan appendix. Deduplicate cross-posts and previous results. Recheck coverage gaps next run.


## Engineering and infrastructure publications

Scan the latest index entries for the sources below on each run. Follow relevant posts to the full first-party article, including architecture diagrams, benchmarks and implementation details. These are engineering sources, not a substitute for the frontier-lab scan above.

| Publisher | Channels | Focus |
| --- | --- | --- |
| Meta Engineering | https://engineering.fb.com/ | Production systems, data infrastructure, ML |
| Cloudflare | https://blog.cloudflare.com/tag/engineering/ | Edge, networking, security, inference |
| Uber Engineering | https://www.uber.com/us/en/blog/engineering/ | Distributed systems, platforms, reliability |
| Netflix TechBlog | https://netflixtechblog.com/ | Resilience, data and platform engineering; some articles may be gated |
| Stripe Engineering | https://stripe.dev/blog/topic/engineering | Payments infrastructure and developer platforms |
| Shopify Engineering | https://shopify.engineering/ | Large-scale application and developer infrastructure |
| GitHub Engineering | https://blog.github.com/engineering/ and https://github.blog/changelog/ | Developer tooling, CI and platform changes |
| Microsoft Engineering | https://devblogs.microsoft.com/engineering-at-microsoft/ | Developer platforms, engineering systems, training |
| Slack Engineering | https://slack.engineering/ | Reliability and backend architecture |
| Dropbox Engineering | https://dropbox.tech/ | Storage, infrastructure and developer productivity |
| Spotify Engineering | https://engineering.atspotify.com/ | Platform engineering and data infrastructure |
| Datadog Engineering | https://www.datadoghq.com/blog/engineering/ | Observability, reliability and security |
| AWS Architecture and Operations | https://aws.amazon.com/blogs/architecture/ and https://aws.amazon.com/blogs/compute/ and https://aws.amazon.com/blogs/mt/ and https://aws.amazon.com/blogs/machine-learning/ | Architecture patterns, cloud compute, operations and AI implementation guides |
| Google Cloud | https://cloud.google.com/blog/products/ai-machine-learning and https://docs.cloud.google.com/release-notes | Cloud AI, infrastructure and dated product changes |
| Azure | https://azure.microsoft.com/en-us/updates/ | Dated product changes; validate architecture guidance against https://learn.microsoft.com/en-us/azure/architecture/ |
| Kubernetes | https://kubernetes.io/blog/ and https://kubernetes.io/releases/ | Releases and technical changes; use https://github.com/kubernetes/enhancements for design proposals |

## Independent technical writing

Check recent entries and select substantive first-person experiments, systems explanations and engineering trade-offs. Treat evergreen archives as context, not new releases. If a site cannot be read, record the gap rather than inferring the contents.

| Publication | Channel | Why follow |
| --- | --- | --- |
| Simon Willison | https://simonwillison.net/ and https://simonwillison.net/atom/everything/ | Hands-on LLM tools, evaluation and security |
| Julia Evans | https://jvns.ca/ | Practical systems, networking and debugging |
| Brendan Gregg | https://www.brendangregg.com/blog/ | Performance analysis, profiling and operating systems |
| Dan Luu | https://danluu.com/ | Measurement, software engineering and systems trade-offs |
| Charity Majors | https://charity.wtf/archive | Observability, production engineering and team practices |
| Martin Fowler and contributors | https://martinfowler.com/recent-changes.html | Architecture, delivery and modernization |
| Will Larson | https://lethain.com/ | Engineering strategy and technical leadership |

## Hacker News discovery

- Check https://news.ycombinator.com/ , https://news.ycombinator.com/show and https://news.ycombinator.com/ask for relevant discussions and launches. The official API and feed semantics are documented at https://github.com/HackerNews/API ; top, new, show and ask feeds are available through https://hacker-news.firebaseio.com/v0/ .
- Use HN to discover practitioner concerns and emerging tools, not as proof of product claims. Open the linked original article, repository, paper or release notes. Record the HN discussion link when useful and distinguish commenters' anecdotes from verified evidence.
- Check a bounded sample (up to 30 top, 20 Show HN and 20 Ask HN items), deduplicate and prioritize relevant items. Record actual coverage, time and access limitations; avoid treating points as a quality score.

## Coverage for the expanded register

- Scan the latest visible entries of each engineering and independent index; use feeds or official release histories if the index is unavailable. Prioritize first-party technical detail and open relevant posts published since the previous successful scan.
- Use architecture guides and design proposals to explain mechanisms, not to imply they were published this week. Record dates from the source, not search crawl dates. Explicitly separate vendor claims, independent evidence and inference.
- Keep a compact appendix with source, channel, date range, relevant items and access gaps. For HN, link both the discussion and the original source where possible. Deduplicate against prior results and cross-posts.
