# China AI landscape | Baseline, 1 January 2027

## Executive view

China's AI ecosystem is not one model race. Large internet and cloud companies can distribute AI through existing products; model-focused companies compete on capabilities and access; infrastructure vendors sell serving and deployment; application and robotics companies turn models into specific workflows. These layers overlap. This is a selected landscape map and hot-topic scan, not a market-share ranking.

## Who is doing what

### Large platforms

- **Alibaba / Qwen:** model family and developer tooling alongside Alibaba Cloud distribution. The [Qwen4 repository](https://github.com/QwenLM/Qwen4) describes hybrid attention and model tooling; [Alibaba Cloud](https://www.alibabacloud.com/en/press-room/new-ai-initiatives-at-hong-kong-summit?_p_lc=1) describes QwenWork and Model Studio. Product availability differs by model and region.
- **ByteDance / Seed:** multimodal and world-model research, linked to content creation. The [SeedWorld launch, 29 December](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) describes controllable scene layout, motion and events. It is a vendor preview, not proof of production robotics performance.
- **Baidu / ERNIE:** [ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview) targets coding, 3D and knowledge work; [Qianfan](https://intl.cloud.baidu.com/en/product/qianfan.html) packages model access and enterprise agent tooling. Preview and product positioning are not customer outcome measures.
- **Tencent / Hunyuan:** [official Hunyuan repositories](https://github.com/Tencent-Hunyuan) cover video, image, 3D and speech work. Check each repository's licence and release date rather than treating all artifacts as one model.

### Model companies

- **DeepSeek:** [API changelog](https://api-docs.deepseek.com/updates/) records V4.1 Flash's 14 December update, including training on NVIDIA and Ascend hardware; image search was added on 25 December. Provider-reported availability and performance need workload testing.
- **Moonshot / Kimi:** [Kimi K3 paper](https://arxiv.org/abs/2607.24653) and [implementation](https://github.com/MoonshotAI/Kimi-K3) describe a multimodal mixture-of-experts model and long-horizon coding. The paper is background, not a December release.
- **Z.ai / Zhipu:** [GLM-5 repository](https://github.com/zai-org/GLM-5) focuses on agentic engineering. [NIST's July assessment of GLM-5.2](https://www.nist.gov/news-events/news/2026/07/caisi-assessment-zais-glm-52) is a useful independent historical check, not a ranking of today's models.
- **MiniMax:** [M4 technical report](https://arxiv.org/abs/2612.11484) and [model repository](https://github.com/MiniMax-M4/MiniMax-M4) describe multimodal MoE, multi-cluster RL and hardware-aware design. Results are author-reported.
- **StepFun:** [Step 3.5 Flash](https://www.stepfun.com/step-3.5-flash) is another model line to track; check dates and access before comparison.

### Infrastructure and applications

- **SiliconFlow** offers inference APIs, reserved instances and private deployment according to its [company overview](https://www.siliconflow.cn/about). It is a serving provider, not simply another model lab.
- **Huawei Ascend** is a hardware/software ecosystem: [TorchNPU](https://github.com/Ascend/pytorch) bridges PyTorch to Ascend devices. Compatibility depends on the documented driver, CANN and framework versions.
- **Shanghai AI Laboratory** publishes [InternLM](https://github.com/InternLM/InternLM) and [LMDeploy](https://github.com/InternLM/lmdeploy); [OpenCompass](https://github.com/open-compass/opencompass) provides evaluation tooling.
- **Shengshu / Vidu** targets video generation and editing; the [October company-issued Q4 preview](https://www.globenewswire.com/news-release/2026/10/7/3376813/0/en/shengshu-technology-launches-vidu-q4-preview-a-next-generation-ai-video-model-built-for-lifelike-performances.html) names creative production as a target, not independently verified revenue.
- **AGIBOT** links robotics, data and simulation. Its [October announcement](https://www.agibot.com/news/newsroom/post-131) describes a proposed framework for measuring productive robot work; field reliability and economics remain separate questions.

## Hot topics

Here “hot” means a recurring technical or commercial signal in the selected sources, not a measured popularity ranking. Some foundational evidence is older than the latest week.

### 1. Agentic coding and post-training
Research: the [Kimi K3 paper](https://arxiv.org/abs/2607.24653) describes long-horizon coding and a multimodal MoE; the [MiniMax M4 paper](https://arxiv.org/abs/2612.11484) describes multi-teacher distillation and RL. Company signal: [Qwen4](https://github.com/QwenLM/Qwen4) and [GLM-5](https://github.com/zai-org/GLM-5) position models around agentic work. Commercial signal: model teams and cloud platforms offer tool-use interfaces; that does not prove a model can safely operate a production repository. Test end-to-end task success, review effort and cost per accepted change.

### 2. Inference efficiency and domestic compute
Research: [MiniMax M4](https://arxiv.org/abs/2612.11484) explores model/system co-design under compute constraints. Company signal: [DeepSeek's 14 December changelog](https://api-docs.deepseek.com/updates/) reports NVIDIA and Ascend training for V4.1 Flash. Startup signal: [SiliconFlow](https://www.siliconflow.cn/about) sells heterogeneous inference and private deployment; [TorchNPU](https://github.com/Ascend/pytorch) exposes an adaptation layer. Compare latency, throughput, memory, portability and operating cost on the same workload. Vendor performance claims are not independent measurements.

### 3. Multimodal generation and controllable worlds
Research/product signal: [ByteDance SeedWorld, 29 December](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) describes explicit control over scene structure and events. [Qwen-Image 3.5](https://qwen.ai/blog?id=qwen-image-3.5) presents generation and iterative editing; its page did not render fully in this scan, so treat details as publisher claims from the indexed announcement. Startup signal: [Vidu Q4 Preview](https://www.globenewswire.com/news-release/2026/10/7/3376813/0/en/shengshu-technology-launches-vidu-q4-preview-a-next-generation-ai-video-model-built-for-lifelike-performances.html) targets production video. Evaluate temporal consistency, edit preservation and usable output per hour, not just demo aesthetics.

### 4. Enterprise integration and deployment
Company signal: [Alibaba Cloud](https://www.alibabacloud.com/en/press-room/new-ai-initiatives-at-hong-kong-summit?_p_lc=1) describes QwenWork and Model Studio; [Baidu Qianfan](https://intl.cloud.baidu.com/en/product/qianfan.html) offers agent development and model access. Infrastructure providers such as [SiliconFlow](https://docs.siliconflow.cn/docs/userguide/introduction) offer private deployment options. These are product descriptions, not proof of demand or realised ROI. Look for public customer case studies with measured outcomes, access control and integration detail.

### 5. Embodied AI and real-world measurement
[SeedWorld](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) describes simulation controls; [AGIBOT's October announcement](https://www.agibot.com/news/newsroom/post-131) proposes Worken for measuring productive work. These are related but not equivalent: simulated control does not establish reliable physical deployment. Watch repeatability, interventions per task, uptime and deployment economics.

## What to investigate next

1. Compare one open-weight model and one hosted API on the same Chinese/English coding or document task. Measure quality, latency and total cost per successful task; check licence and data residency before deployment.
2. Test whether cross-provider inference evaluation is a real buyer problem: compare current serving tools and ask what operational failure a new layer would solve. Existing platforms already offer parts of it.
3. For industrial or creative workflows, look for repeat customer usage and independently measured outcomes before treating demos as commercial traction.

## Evidence and limits

This is a targeted baseline, not a census or a fully independent benchmark. Model cards and company announcements describe their own work. [NIST's July assessment](https://www.nist.gov/news-events/news/2026/07/caisi-assessment-zais-glm-52) is independent but historical and specific to GLM-5.2. Publication and event dates differ; older material above is labelled as context. No revenue, funding, market-share or comparative performance claims are inferred. Chinese-language reporting can surface leads; verify with original papers, product documentation or customer evidence. The next weekly run should measure new activity and note missing coverage.
