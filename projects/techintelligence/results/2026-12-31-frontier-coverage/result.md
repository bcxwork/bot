# Frontier coverage catch-up — 31 December 2026

This is a targeted coverage correction, not a full weekly scan. The next scan is scheduled for 4 January.

## Tencent UniRL: shared runtime for generative RL

[Tencent's implementation](https://github.com/Tencent-Hunyuan/UniRL) and [paper](https://arxiv.org/abs/2612.35213) describe a shared distributed post-training runtime for autoregressive and diffusion models. A trajectory tree tracks stage outputs and rewards for credit assignment; the controller coordinates placement and scoring. For platform teams, the interesting question is whether a common rollout/scoring interface can reduce duplicated training infrastructure across model types.

The paper was first submitted 21 December and revised 28 December. The authors report 2.5x throughput **only for their native colocated diffusion comparison against VeRL-Omni**; this is not a general speedup or independently reproduced result. Treat as December catch-up, not a January launch.

## Coverage changes

The [live source register](../../context/frontier-labs.md) now explicitly includes Tencent Hunyuan, Baidu ERNIE and Amazon Nova. [Baidu's dated index](https://ernie.baidu.com/research/) lists its latest visible item on 11 November; [Nova 2 document history](https://docs.aws.amazon.com/nova/latest/nova2-userguide/doc-history.html) and [AWS What's New](https://aws.amazon.com/about-aws/whats-new/) should both be checked. [Nova 2.5 Sonic](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-nova-2.5-Sonic/) is October context, not a new weekly release. Check publication dates rather than repository activity dates. No claim of comprehensive current-week coverage is made here.
