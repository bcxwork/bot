# How robots use language and vision to sense, reason and act

Deep dive | 1 January 2027

## Bottom line

A robot usually does not send camera pixels to a text-only LLM and let the LLM drive motors. A language or vision-language model can interpret instructions and visual context, choose or revise a task plan, or condition an action policy. A vision-language-action model (VLA) can predict robot actions from images, instructions and robot state. A separate controller, motion planner and safety system turn permitted actions into physical motion and monitor it. Some systems combine these layers; others use no language model at all.

The strongest demonstrations now combine pretrained visual-language knowledge with robot demonstrations and closed-loop feedback. General-purpose, reliable autonomy in arbitrary environments remains unproven. NVIDIA Isaac ROS is useful infrastructure for the perception, mapping, planning and integration layers; it is not by itself an autonomous LLM or a safety-certified controller.

## 1. The actual perception-to-action loop

A useful reference architecture is:

    Physical world
      ↓ cameras / depth / lidar / joint encoders / force sensors
    Time-aligned sensor messages and calibrated coordinate frames
      ↓
    Perception and state estimation
      ├─ geometry: depth, pose, map, robot configuration
      └─ semantics: objects, language, visual features, uncertainty
      ↓
    Task reasoning / policy
      ├─ planner: choose a constrained skill or subgoal
      └─ VLA: predict an action or short action sequence
      ↓
    Motion planning / validation / independent safety controls
      ↓
    Robot controller → actuators
      ↓
    Observe outcome, replan or stop

This is a design pattern, not a claim that every model exposes every intermediate representation. Some VLAs directly predict actions from image embeddings without a human-readable scene graph. Some classic systems use detection, geometry and a planner without an LLM. Safety controls must not depend on an LLM's verbal assurance.

### Sense: from photons to useful state

A camera produces images; a depth camera or lidar can contribute distances, encoders report joint positions, and force or tactile sensors can reveal contact. Each sensor has its own rate, uncertainty and frame of reference. Time synchronization and calibration are necessary before a pixel, point cloud and robot pose can describe the same physical event.

A vision encoder turns image patches into numeric features or tokens. A vision-language model (VLM) combines these with text tokens to answer questions, identify relevant objects or propose subgoals. A text-only LLM instead needs a separate perception component to translate observations into structured or textual state. Neither approach automatically provides precise metric geometry: a model saying “the cup is on the left” is not a calibrated 3D pose. Depth, tracking and coordinate transforms can supply that geometry.

State estimation can combine measurements over time, for example visual odometry or simultaneous localization and mapping (SLAM) for a mobile robot. An estimate can be stale or wrong when objects are occluded, reflective or moving. A trustworthy interface should carry timestamps, frames and uncertainty rather than only a confident sentence.

### Reason: from goal to feasible subgoals

A high-level planner may translate “put the blue box in the left bin” into: identify the box and bin; verify reachability; grasp; move; release; verify. A vision-language reasoner can propose steps or use tools to inspect the scene. The system must still check whether a skill is available and whether its preconditions hold. If the box is absent or the bin is ambiguous, ask for clarification or stop rather than invent a pose.

[SayCan](https://arxiv.org/abs/2204.01691) illustrated this separation in 2022: language-model scores for useful skills were combined with learned affordance estimates of what the robot could actually do. [PaLM-E](https://arxiv.org/abs/2303.03378) incorporated sensor modalities into an embodied language model. These are historical approaches, not current performance ceilings.

### Act: from a subgoal to motion

There are at least three different interfaces:

1. **Skill call:** a planner invokes a prebuilt operation such as pick(object_id) or navigate(goal). The skill contains its own perception, planning and control.
2. **Discrete action tokens:** a VLA can be trained to predict tokens that encode discretized robot actions. [RT-2](https://arxiv.org/abs/2307.15818) and [OpenVLA](https://arxiv.org/abs/2406.09246) are examples of this approach. A decoder maps the tokens back to robot commands.
3. **Continuous action chunks:** a vision-language backbone can condition a learned action head that predicts a short sequence of continuous controls. [π0](https://arxiv.org/abs/2410.24164) uses flow matching; [GR00T N1](https://arxiv.org/abs/2503.14734) combines a VLM with a diffusion-transformer action head trained with flow matching. The current [GR00T N1.7 repository](https://github.com/NVIDIA/Isaac-GR00T) describes a VLM plus denoising action head and relative end-effector actions.

An action might represent a change in end-effector pose, joint targets or gripper state. The representation and normalization are specific to the robot and training setup. A VLA prediction is not necessarily a motor torque. A controller translates validated targets or trajectories into actuator commands using feedback; the fastest physical loops normally run separately from the expensive model inference. A learned action sequence is often executed in part, then refreshed from a new observation.

A ROS 2 action is a different concept from a model's numeric action: it is a long-running client/server interaction with a goal, feedback, result and cancellation. See the [ROS 2 action design](https://design.ros2.org/articles/actions.html).

### Close the loop

After a motion, verify the outcome with fresh observations: did the gripper actually hold the box, and did the box end up in the requested bin? A successful command acknowledgement is not proof of physical success. On failure, update state and choose a bounded retry, a different observation, human help or a safe stop. Enforce limits and emergency stopping outside the learned policy; a model's confidence is not a safety certification.

## 2. Worked example: sort a box into a bin

| Stage | Input | Output or check |
| --- | --- | --- |
| Understand | User instruction and current camera view | Select the requested object and destination; clarify ambiguity |
| Locate | RGB/depth, calibrated camera-to-robot transform | Estimate object pose and uncertainty in the robot frame |
| Plan | Pose, robot state, scene obstacles, gripper constraints | Feasible approach and placement plan, or reject |
| Execute | Validated trajectory or bounded policy output | Controller moves; independent limits remain active |
| Verify | New camera and gripper observations | Confirm grasp and placement; replan or request help if not verified |

Two legitimate implementations: a language planner calls a geometric pick-and-place skill, or a trained VLA predicts short motion chunks conditioned on images, instructions and robot state. A hybrid can use both. The geometric pipeline can work without an LLM; the VLA needs training data and hardware-specific action mapping. The table is an illustrative design, not a claim that one product implements every step.

## 3. What the state of the art looks like

| Approach | Evidence and contribution | Limit |
| --- | --- | --- |
| Language plus skill affordances | [SayCan](https://arxiv.org/abs/2204.01691) grounds skill selection using feasibility scores | Limited to available skills and the quality of the affordance estimates |
| Multimodal embodied reasoning | [PaLM-E](https://arxiv.org/abs/2303.03378) incorporates sensor inputs in a language model | Reasoning about an image is not a complete robot controller |
| Direct action tokens | [RT-2](https://arxiv.org/abs/2307.15818) and [OpenVLA](https://arxiv.org/abs/2406.09246) fine-tune VLMs to output encoded actions | Discretization and inference latency can limit fine control; adaptation matters |
| Continuous action head | [π0](https://arxiv.org/abs/2410.24164) and [GR00T N1](https://arxiv.org/abs/2503.14734) condition flow-based action generation on visual-language features | Performance depends on training distribution, robot action space and runtime |
| Generalization and longer tasks | [π0.5](https://arxiv.org/abs/2504.16054) combines heterogeneous training signals and semantic subtasks; [π1](https://www.pi.website/blog/pi1) reports action-native multimodal pretraining and longer task evaluations | Authors' results on their setups do not establish arbitrary-task reliability |
| Whole-body and multi-robot reasoning | [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) separates embodied reasoning ER 2, VLA control and an on-device variant | VLA access is described as early access; results vary substantially by task |
| Deployable VLA stack | [GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) offers weights, inference, fine-tuning and evaluation paths for supported embodiments | Separate code and weight terms apply; a new robot needs data and action mapping validation |

The latest examples are not a leaderboard. Tasks, hardware, training sets, intervention policies and evaluation protocols differ. For example, Google's July 2026 post reports 36% for screwing a bulb and 92% for unscrewing one in its selected multi-finger evaluation. These are vendor-reported task-specific figures, not universal robot success rates. Physical Intelligence reports over 10,000 evaluation episodes and 600 hours across its π1 study; its task selection and methodology still matter.

The [openpi repository](https://github.com/Physical-Intelligence/openpi) exposes π0, π0-FAST and π0.5, not necessarily every later model. [Unitree's UnifoLM-WLA](https://github.com/unitreerobotics/unifolm-wla) is a China-side example of a humanoid policy stack with action-expert training materials. Its performance and data claims are vendor-reported. Model weights, code, datasets and hardware support have distinct terms.

## 4. How these models are trained

1. Collect synchronized observations, language or task labels, robot state and actions. Teleoperation and demonstrations are expensive but establish what the robot actually did. Web video can teach semantic or motion priors; it usually does not supply directly usable robot joint commands.
2. Pretrain a visual-language backbone on broad data, then co-train or fine-tune using robot trajectories. Align camera views, normalize action units and map each embodiment's controls. A gripper and a five-finger hand do not share an action space automatically.
3. Train an action head to predict demonstrated actions, or an action distribution, conditioned on observation and instruction. Flow/diffusion methods generate continuous action sequences through iterative denoising or vector-field integration. Autoregressive models instead predict a sequence of action tokens. Neither formulation removes the need for closed-loop testing.
4. Optionally use simulation, synthetic data or reinforcement learning to improve coverage and recovery. Simulation is useful for iteration but can miss friction, contact, camera artifacts and mechanical wear. Test transfer on held-out real tasks.
5. Evaluate on new scenes and instructions, count human interventions and failures, and check the full system against a non-language baseline. Distinguish offline prediction accuracy from a successful physical rollout.

The [π0 paper](https://arxiv.org/html/2410.24164) and [GR00T N1 paper](https://arxiv.org/html/2503.14734) describe flow-based action heads. [π0.5](https://arxiv.org/html/2504.16054) describes mixed data and semantic subtasks. [VLAFlow](https://arxiv.org/abs/2607.01586) highlights how differing data, action spaces and evaluation protocols complicate comparisons.

## 5. NVIDIA Isaac ROS: what the linked page actually provides

The [Isaac ROS product page](https://developer.nvidia.com/isaac/ros) describes ROS 2 packages and NVIDIA-accelerated integration. Its “agent-friendly” language also covers developer tooling; it does not mean every ROS node is an LLM. ROS 2 provides communication and orchestration primitives, not learned intelligence by itself.

| Component | Role in a robot | Not the same as |
| --- | --- | --- |
| [Visual SLAM](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_visual_slam/index.html) | Estimate camera motion and map/localize from visual input | Understanding a task instruction |
| [nvBlox](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_nvblox/index.html) | Build a 3D scene representation from depth data for planning | A complete semantic world model |
| [Pose estimation / FoundationPose](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_pose_estimation/index.html) | Estimate and track an object's 6D pose under the package's input assumptions | Selecting what the user meant |
| [cuMotion](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_cumotion/index.html) | Accelerated motion planning for robot trajectories | An LLM or independently certified safety function |
| [NITROS](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nitros) | Efficient transport of data in accelerated ROS pipelines | A perception or reasoning model |
| [Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T) | VLA policy and training/inference tooling for supported robot embodiments | The entire ROS graph or robot safety controller |
| [Isaac Sim](https://developer.nvidia.com/isaac/sim) / [Isaac Lab](https://developer.nvidia.com/isaac/lab) | Simulation and robot-policy training/evaluation workflows | Proof that sim results transfer to real hardware |

ROS 2 nodes exchange messages, services and long-running actions; [ROS actions](https://design.ros2.org/articles/actions.html) support goals, feedback, results and cancellation. [MoveIt](https://moveit.picknik.ai/main/doc/concepts/motion_planning.html) documents motion planning; [ros2_control](https://control.ros.org/rolling/doc/getting_started/getting_started.html) describes the hardware/controller layer. Check exact package versions, hardware, licences and supported combinations before building.

### Two concrete NVIDIA examples

**Classical perception and planning:** NVIDIA's [versioned pick-and-place tutorial](https://nvidia-isaac-ros.github.io/v/release-3.2/reference_workflows/isaac_manipulator/tutorials/tutorial_pick_and_place.html) uses RT-DETR for detection, FoundationPose for 3D pose, nvBlox for scene reconstruction and cuMotion for planning. It orchestrates ROS actions and gripper control. It assumes a static scene during detection and pose estimation and supports particular objects and hardware. No LLM is required for that pipeline. NVIDIA explicitly says its demonstrated obstacle avoidance is not a safety function.

**Language plus learned actions:** NVIDIA's [16 December 2026 Jetson article](https://developer.nvidia.com/blog/build-your-next-ai-project-using-open-models-on-nvidia-jetson) and [reference repository](https://github.com/NVIDIA-AI-IOT/Policy-Gated-Factory-Robot-Orchestrator-Reference) describe a simulated factory: a language-driven operator interface, perception VLM and user-trained GR00T policy are coordinated by a policy-checking service, which dispatches ROS 2 commands and verifies outcomes. The reference distinguishes a scripted baseline from a learned-motion profile requiring demonstrations and a trained checkpoint. It is a simulation reference, not a certified physical deployment. The reference also distinguishes software licences from model/container/asset terms.

## 6. What remains unsolved

- **Grounding and uncertainty:** visual language can misidentify an object; depth and transforms can be noisy. Occlusion, reflective surfaces and moving objects make state estimates stale. A plausible description is not a verified pose.
- **Generalization:** new homes, lighting, objects, robot kinematics and tasks can break a learned policy. Cross-embodiment transfer requires compatible observations and action mappings, often with adaptation data. A benchmark on one robot does not imply plug-and-play transfer.
- **Long-horizon reliability:** errors compound across steps. Even if each of ten independent steps succeeded with probability 0.95, the whole sequence would succeed only about 0.60 of the time. This is an illustrative calculation; real errors are often correlated.
- **Contact-rich control:** grasping, insertion, deformable objects and slip require fast feedback and often force/tactile information. Vision-language understanding alone does not solve contact dynamics.
- **Real-time and failure handling:** inference, network, sensor and controller delays differ. Define timeouts, stale-data handling, bounded retries, safe stops and fallback modes. Do not place a remote language model in the only safety-critical loop.
- **Safety and validation:** learned predictions and collision checks are not certified safety controls. Independent protective systems, risk assessment and appropriate professional validation are needed before physical operation. Test near misses and failure modes in simulation or controlled, supervised settings.
- **Data and economics:** diverse demonstrations cost time and hardware. Synthetic data can help but may miss real physics. Measure interventions, successful tasks per hour, maintenance and cost per successful task rather than relying on a cherry-picked video.
- **Evaluation:** scene splits, task definitions, demonstrations, human assistance and success rubrics differ. Report uncertainty, failure distribution and operating envelope. Compare against a classical baseline and do not infer field readiness from simulation or offline action prediction.

## 7. A practical evaluation plan

Start with a benign tabletop sorting task in simulation. Compare a scripted geometric baseline, a language planner over existing skills, and a VLA policy where compatible. Hold the scene, robot, task distribution and time budget fixed. Vary unseen objects, clutter, viewpoint, instruction ambiguity and disturbances one at a time. Log the observation, selected subgoal, policy output, controller result and independently checked final state.

Measure end-to-end success, intervention rate, time to completion, recovery, latency, and cost per successful task. Separate perception, planning and execution failures. Test explicit stop and stale-sensor behavior in a controlled environment; do not treat the simulation as a safety certification. No hardware tests were performed for this report.

## Reading path

1. [SayCan](https://arxiv.org/abs/2204.01691) for language-to-skill grounding, then [RT-2](https://arxiv.org/abs/2307.15818) for action tokens.
2. [π0](https://arxiv.org/abs/2410.24164) and [π0.5](https://arxiv.org/abs/2504.16054) for action heads and training; [Open X-Embodiment](https://arxiv.org/abs/2310.08864) for cross-robot data.
3. [NVIDIA Isaac ROS](https://developer.nvidia.com/isaac/ros) and the [versioned pick-and-place walkthrough](https://nvidia-isaac-ros.github.io/v/release-3.2/reference_workflows/isaac_manipulator/tutorials/tutorial_pick_and_place.html) for the concrete systems layer.
4. [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/), [π1](https://www.pi.website/blog/pi1) and [GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) for current developer and research directions. Read their evaluation conditions and access terms.

## Evidence limits

This is a synthesis of selected original papers, official documentation and vendor reports, not an independent benchmark or a claim of a single winning model. The linked NVIDIA pick-and-place tutorial is explicitly version 3.2; check the current documentation and compatibility matrix before implementation. Some ROS documentation endpoints denied access, so the ROS action design and controller documentation were used as primary references. The proposed architecture and evaluation plan are analysis, not verified behavior of every listed system.
