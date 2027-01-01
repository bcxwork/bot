# AI robotics

Status: active watch  
Cadence: weekly through Tech Intelligence  
Baseline checked: 2027-01-01

## Scope

Track embodied AI: perception, vision-language-action policies, world models, simulation, robot learning, control interfaces and deployment evidence. Cover industrial manipulation and mobile robots as well as humanoids. Distinguish simulation, teleoperation, autonomous trials and sustained production use.

## Questions

- Does a policy generalize to new objects, tasks, sites or robot hardware? What data and fine-tuning were needed?
- What are success rate, interventions, throughput, uptime and failure modes on a stated task distribution?
- Is the claim backed by a reproducible paper, code or dataset, a vendor demo, or a customer deployment? What is still human-operated?
- How do safety boundaries, control loops, data collection and hardware costs affect practical use?

## Primary sources

- [NVIDIA Isaac ROS](https://developer.nvidia.com/isaac/ros) and [policy-gated factory reference](https://github.com/NVIDIA-AI-IOT/Policy-Gated-Factory-Robot-Orchestrator-Reference) for perception-to-action integration
- [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) for embodied reasoning and VLA claims
- [Unitree UnifoLM-WLA](https://github.com/unitreerobotics/unifolm-wla) for China-side model and embodiment support

- [Physical Intelligence research](https://www.pi.website/blog/pi1) and [openpi](https://github.com/Physical-Intelligence/openpi)
- [Google DeepMind Robotics](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world/) and [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment)
- [NVIDIA Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T) and [technical workflow](https://developer.nvidia.com/blog/develop-humanoid-robot-policies-end-to-end-with-nvidia-isaac-gr00t/)
- [AGIBOT announcements](https://www.agibot.com/news/newsroom/post-131) and [Unitree products](https://www.unitree.com/g1/) for China-side hardware and deployment leads
- [LeRobot](https://github.com/huggingface/lerobot) and [DROID](https://droid-dataset.github.io/) for datasets and implementations

## Review threshold

Highlight new real-robot results with task definitions and intervention data, reproducible model or dataset releases, or verified deployment evidence. Flag demo-only claims and missing baselines. Do not infer production reliability from a video.

[Baseline findings](../../results/2027-01-01-techintelligence-special-interests/result.md#ai-robotics)

[Perception-to-action deep dive](../../results/2027-01-01-techintelligence-robot-perception-reasoning-action/result.md)
