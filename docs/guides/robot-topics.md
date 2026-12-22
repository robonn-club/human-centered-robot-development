# Seven topics add depth once the checklist is done

Start with the [checklist](../index.md). Come here when you design a robot, review one,
or want to know why a card matters.

This page explains common risks and safe ways to learn. It does not certify a robot or replace
a qualified safety assessment.

Learn security controls in simulation or with demo nodes that drive no motors. Never connect a
lab keystore, a permissive policy or a test password to a deployed robot.

## Map the robot system before selecting controls { #map }

A robot is a system of people, software, networks, sensors, actuators, and deployment paths.

### Draw the system that actually operates

Include onboard computers, sensors, actuators, middleware, operator stations, remote services, and physical interfaces.

Add development workstations, source repositories, build agents, artifact stores, update services, and maintenance tools.

Mark trust boundaries where data, commands, credentials, or software cross between owners or security zones.

- Name each node, process, host, network, and external service.
- Label command, telemetry, sensor, identity, and update flows.
- Record which people and services can read, write, deploy, or administer each component.

### Connect assets to specific harms

List assets across confidentiality, integrity, and availability, then include physical safety and privacy.

Trace each plausible threat to a robot function and its operating context. A changed perception result could alter motion; denied telemetry could hide a fault.

Use scenarios to expose dependencies. Avoid treating a component list or generic risk score as the threat model.

- Ask what an unauthorized command, altered sensor value, or unavailable service could cause.
- Include malicious activity, operator error, component failure, and supply-chain compromise.
- Assign an owner to each risk and record assumptions that need validation.

### Fill in a one-page threat model { #threat-model }

Write one row per step before you change a robot that can move. Keep the page beside the
system diagram.

| Step | Write down |
|---|---|
| 1. System | Name, owner, purpose, users, and the hardware, software and services it uses |
| 2. Assets | Private data, credentials, software, important actions and physical safety |
| 3. Actors | Users, administrators, vendors, services and people with physical access, and what each can do |
| 4. Entry points | Topics, SSH, web panels, USB, sensors and update channels, and the boundary each one crosses |
| 5. Unwanted events | A specific action, its likely path, its impact and the protection already in place |
| 6. Controls | One control per event, its owner, how you check it works, and how you recover |
| 7. Assumptions | Risks you accept and why, open questions, and the next review date |

Five questions find the gaps:

- Could someone read private data or pose as a user?
- Could someone change software, data, settings or commands?
- Could someone make an important service unavailable?
- Could someone bypass a safety limit or disrupt motion?
- Could an AI component read hostile content, leak data or take an unintended action?

Review the model after a major update, a new network connection, a new user role or a changed
purpose.

**Takeaway:** Keep the diagram and risk register together. Revisit them whenever the task, software, network, operator, or deployment path changes.

Sources: [ROS 2 robotic systems threat model](https://design.ros2.org/articles/ros2_threat_model.html) · [NIST SP 800-82 Revision 3: Operational Technology Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) · [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)

## Connect cybersecurity failures to physical safety { #safety }

Security changes can affect timing, sensing, control, and availability, so evaluate them alongside system safety.

### Trace the path from compromise to harm

For each safety-relevant function, identify its inputs, command sources, limits, dependencies, and responsible owner.

Consider spoofed or stale sensors, unauthorized commands, resource exhaustion, delayed messages, and failed updates.

Ask whether a control could block a needed message, delay a deadline, remove operator visibility, or interfere with a protective function.

- Review command and trajectory limits at the lowest suitable control layer.
- Separate application security assumptions from safety-rated functions and their validation evidence.
- Coordinate cybersecurity changes with the functional-safety owner and operations team.

### Define safe behavior for each fault

Do not assume that stopping, continuing, or disconnecting is always safe. The correct response depends on the robot and hazard analysis.

Define expected behavior for lost communications, compromised nodes, overload, invalid sensor data, expired credentials, and interrupted updates.

Use the applicable robot and application safety process. Industrial robot standards have defined scopes and do not cover every service or consumer robot.

- Name who can authorize a safe-state decision and return the robot to service.
- Document effects on people, equipment, work cells, and adjacent systems.
- Review the integrated application, including end effectors and mobile bases.

**Takeaway:** Validate security controls against both cyber objectives and safety requirements before deployment. Simulation helps, but it does not replace required safety validation.

Sources: [NIST SP 800-82 Revision 3: Operational Technology Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) · [ISO 10218-1:2025: Industrial robot safety requirements](https://www.iso.org/standard/73933.html) · [ISO 10218-2:2025: Industrial robot applications and robot cells](https://www.iso.org/standard/73934.html)

## Secure ROS 2 communication with explicit identities and permissions { #ros-2 }

ROS 2 can use DDS-Security, but deployments need configured identities, permissions, and enforcement.

### Create a policy from the communication graph

List the nodes that publish, subscribe, call services, use actions, and access parameters for each operating mode.

Give each participant only the operations it needs. Treat actuator commands, safety-related data, credentials, and private sensor streams as high-impact resources.

ROS 2 security behavior depends on the distribution and middleware implementation. Check the matching documentation and vendor support before deployment.

- Use distinct identities or enclaves for nodes with different trust and access needs.
- Protect certificate authorities and private keys; avoid copying development keystores into production.
- Review discovery and cross-host communication alongside topic and service permissions.

### Enforce policy and test allowed and denied behavior

Security is not necessarily active just because security files exist. Confirm that the intended runtime settings enable security and enforce policy.

Test that authorized nodes communicate and unauthorized nodes cannot read or write protected interfaces.

A ROS domain ID groups discovery traffic. It does not replace authentication, access control, or network segmentation.

- Test the selected middleware, distribution, launch files, containers, and deployment environment.
- Check startup failure behavior when identities or signed permissions are missing or invalid.
- Use the repository's isolated SROS 2 demo before connecting a robot or actuator driver.

### Discovery settings do not lock anyone out

ROS 2 looks for every node on the same subnet by default. We tested these settings on
2026-12-21 with Fast DDS, across containers on one network.

| Protection on the robot | Stranger with default settings | Stranger that lists the robot's address |
|---|---|---|
| None, Lyrical and Jazzy | Reads and commands | Reads and commands |
| `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, Lyrical and Jazzy | Blocked | Reads and commands |
| `ROS_LOCALHOST_ONLY=1`, Jazzy | Blocked | Reads and commands |
| `ROS_LOCALHOST_ONLY=1`, Lyrical | Reads and commands | Reads and commands |
| Firewall that denies incoming traffic, Lyrical | Blocked | Blocked |
| SROS 2 with enforcement, Lyrical | Blocked | Blocked |

A domain number is not a password: a stranger that used the same `ROS_DOMAIN_ID` read the
topics. `rmw_zenoh` ignores the discovery range. Use the [firewall card](../security/shared-wifi.md)
first, and [SROS 2](../labs/ros2-sros2-lab.md) when you need identity checks.

### Enforce SROS 2, or nodes can run unprotected

With security enabled and a node's keys missing, the node started without protection. With
`ROS_SECURITY_STRATEGY=Enforce`, it stopped with an error instead.

In the same test, a packet capture showed message text without SROS 2 and none with it. SROS 2
protects ROS traffic, not people who connect through a web bridge such as rosbridge.

**Takeaway:** Treat SROS 2 as one layer. It does not secure host operating systems, physical ports, build systems, unsafe node logic, or safety functions by itself.

Sources: [ROS 2 Lyrical security concepts](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/About-Security.html) · [ROS 2 Lyrical SROS 2 setup tutorial](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/Introducing-ros2-security.html) · [SROS 2 tools and tutorials](https://github.com/ros2/sros2/tree/lyrical) · [ROS 2 DDS-Security integration design](https://design.ros2.org/articles/ros2_dds_security.html) · [ROS 2 discovery settings](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Improved-Dynamic-Discovery.html) · [ROS 2 robotic systems threat model](https://design.ros2.org/articles/ros2_threat_model.html) · [Repository SROS 2 messaging lab](../labs/ros2-sros2-lab.md)

## Protect robot data from collection through deletion { #data }

Robot data can expose people, places, tasks, system behavior, and credentials.

### Inventory data and its destinations

Map camera, audio, lidar, location, map, telemetry, diagnostics, and operator data to the nodes and services that handle them.

Logs and motion data can reveal activities even when they do not contain names. Review access, cloud transfers, support access, and retention.

Collect only what the task needs. Explain recording and data use to affected people where the setting requires it.

- Classify data by sensitivity, operational impact, and retention need.
- Restrict access to recordings, maps, logs, credentials, and update metadata.
- Define retention, deletion, backup, export, and incident-evidence handling.

### Protect data across trust boundaries

Protect data in transit and at rest where supported, and manage keys separately from the data they protect.

Check whether developer tools, vendor support, crash reporting, or cloud services receive data beyond the robot itself.

Data protection does not remove privacy duties or justify collecting unnecessary information.

- Use separate access for operators, developers, administrators, and service providers.
- Remove secrets from source, build logs, telemetry, and issue reports.
- Review data flows when enabling new sensors, remote operation, or analytics.

**Takeaway:** Keep a current data-flow diagram beside the system architecture. Reassess it when a sensor, service, or support workflow changes.

Sources: [NIST IR 8259 Revision 1: Foundational Cybersecurity Activities for IoT Product Manufacturers](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8259r1.pdf) · [NIST IR 8228: Managing IoT Cybersecurity and Privacy Risks](https://csrc.nist.gov/pubs/ir/8228/final) · [ROS 2 robotic systems threat model](https://design.ros2.org/articles/ros2_threat_model.html)

## Secure developer machines, dependencies, builds, and robot updates { #updates }

A compromised development or deployment path can change what runs on the robot.

### Protect the path from source to robot

Map source control, dependency resolution, build agents, signing, artifact storage, release approval, and installation on each robot.

Restrict who can change code, policies, build configuration, signing keys, and update channels.

Keep production credentials out of developer workstations and test systems when separate credentials are practical.

- Review dependencies and vendor components for support status and security advisories.
- Protect release artifacts and verify their origin and integrity during installation.
- Record what version and configuration each robot runs.

### Plan updates and recovery together

Test updates on representative systems before deployment. Check effects on timing, communications, sensors, motion, and safety functions.

Define how an interrupted or failed update is detected and recovered. Make rollback rules compatible with safety and security requirements.

Track end-of-support dates for the operating system, middleware, firmware, drivers, and cloud services.

- Keep a trusted recovery image and documented recovery owner.
- Rotate exposed credentials and revoke compromised identities.
- Review the update process after supplier, build, or network changes.

**Takeaway:** Treat build and update services as robot control infrastructure. Include them in threat models, access reviews, and incident response.

Sources: [NIST IR 8259 Revision 1: Foundational Cybersecurity Activities for IoT Product Manufacturers](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8259r1.pdf) · [NIST SP 800-82 Revision 3: Operational Technology Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) · [ROS 2 robotic systems threat model](https://design.ros2.org/articles/ros2_threat_model.html) · [SROS 2 tools and tutorials](https://github.com/ros2/sros2/tree/lyrical)

## Verify AI tools, model files, and agent permissions { #ai }

AI components can introduce risks through fake downloads, compromised packages, unsafe model files, and over-permissioned agents.

### Verify the project and release

Search rank, stars, forks, copied branding, and a polished README do not prove that a project is official. Follow release links from the publisher’s own site and verify the repository owner, package namespace, version, and artifact identity.

In April 2026, Microsoft documented fake GitHub repositories posing as DeepSeek V4 download pages. The releases delivered information-stealing malware. Attackers also used a fake OpenClaw token reward to lure developers into connecting crypto wallets.

A fraudulent copy and a compromised release are different incidents. Confirm which project identity and version the publisher says are trusted before using either.

- Check the organization account and release links against the project’s official documentation.
- Inspect install scripts, package names, workflow files, and release changes before execution.
- Treat unsolicited token offers, wallet connection requests, and private download links as suspicious.

### Treat packages and model files as executable inputs

A compromised package can run during installation or import and expose tokens, API keys, and CI credentials. A 2026 NHS England alert listed affected npm and PyPI packages, including Mistral AI client packages.

Some model formats can execute code when software loads them. Prefer safetensors when available, pin a reviewed model revision, and inspect repositories before enabling remote code. A clean scanner result does not prove that a file is safe.

- Use lockfiles and fixed versions for packages, models, plugins, and agent skills.
- Verify release checksums or signatures when publishers provide them.
- Test unfamiliar artifacts in an isolated environment without production credentials.

### Limit agent access and protect robot behavior

Instructions inside issues, documentation, web pages, or data can try to redirect an AI agent. Limit each agent to the tools and data its task needs, and require human approval for sensitive writes, deployments, and credential use.

For robotics, keep model and agent tools outside safety-rated control authority. Test generated changes in simulation or controlled conditions, then validate the complete application before hardware operation.

Treat model output as untrusted too. Check it before it reaches a shell, a database or the
robot, because a prompt is not an access-control boundary.

- Keep secrets out of agent workspaces and restrict network access where practical.
- Log tool calls, and keep a way to stop an agent and revoke its credentials.
- Separate code generation, build approval, release signing, and robot operation permissions.
- Review how an agent behaves when model services, tools, or communications fail.

### Check what “open source” means for the project

A downloadable model or published weights do not by themselves establish that an AI system meets the Open Source Initiative definition. Check the license and whether the project documents the code and data information needed to study and modify it.

Record usage restrictions, support expectations, model provenance, and known limits before placing a component in a robot product or research system.

- Read the actual license and model-card terms before redistribution or commercial use.
- Keep provenance and fixed revisions for the model, tokenizer, runtime, and data transformations.
- Do not treat popularity or a platform badge as an independent security audit.

**Takeaway:** Verify the publisher, pin reviewed artifacts, and limit agent permissions. For robots, keep AI tools separate from safety-rated control and validate every deployed change.

Sources: [Microsoft: AI brands as bait](https://www.microsoft.com/en-us/security/blog/2026/06/08/ai-brands-as-bait-how-threat-actors-are-using-the-ai-hype-in-social-engineering/) · [NHS England: npm and PyPI supply-chain alert](https://digital.nhs.uk/cyber-alerts/2026/cc-4781) · [Kaspersky: malicious AI models on Hugging Face](https://www.kaspersky.com/about/press-releases/kaspersky-finds-malicious-ai-models-on-hugging-face-getting-remote-access-to-victims-devices) · [Hugging Face model pickle scanning](https://huggingface.co/docs/hub/security-pickle) · [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [OX Security: OpenClaw developer phishing campaign](https://www.ox.security/blog/openclaw-github-phishing-crypto-wallet-attack/) · [Open Source Initiative: Open Source AI Definition](https://opensource.org/ai/open-source-ai-definition) · [OWASP Top 10 for LLM applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) · [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

## Verify controls and prepare a safe incident response { #respond }

Evidence should show which controls work, under which configuration, and what remains untested.

### Test in stages with clear acceptance evidence

Start with static review and simulation, then use an isolated non-actuating setup where appropriate.

For each test, record the platform, software versions, configuration, expected result, observed result, and known limits.

Test normal operation and failure cases. Include denied access, stale or invalid messages, resource exhaustion, network loss, expired credentials, and update interruption where relevant.

- Verify least-privilege policies with both allowed and denied operations.
- Check that logging does not expose secrets or unnecessary sensor data.
- Have the system owner approve any test that could affect motion or safety functions.

### Respond through the robot's safety and ownership process

Protect people first. Have the authorized operator follow the robot's approved safe-state procedure before containment changes.

Preserve useful evidence and note robot state, active software, command source, network connections, and actions already taken.

Restore only from trusted sources. Recheck software, identities, permissions, configuration, and safety behavior before returning the robot to service.

- Name incident contacts for operations, security, privacy, and the manufacturer.
- Do not isolate power or networking until an authorized person assesses physical consequences.
- Record recovery results and update the threat model with lessons learned.

For an AI agent, stop its automation and revoke its tokens from a separate trusted device.
Preserve the service logs and review what the agent could change.

For stolen passwords or tokens, follow [Something is wrong](../security/something-wrong.md).
For leaked personal data, follow [Data got out](../privacy/data-leak.md).

**Takeaway:** A test result applies only to its documented configuration. Revalidate after material changes and keep unresolved limitations visible.

Sources: [NIST SP 800-82 Revision 3: Operational Technology Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) · [ROS 2 Lyrical SROS 2 setup tutorial](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/Introducing-ros2-security.html) · [Repository SROS 2 messaging lab](../labs/ros2-sros2-lab.md) · [BSI guide for digital first responders](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/CSN/210712_Leitfaden_Digitaler_Ersthelfer.html) · [NIST SP 800-61 Revision 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

---

**Audience:** Robot builders who need more depth than the checklist.
**Scope:** Architecture and threat model, safety, ROS 2, data, build and update paths, AI components and recovery.
**Testing status:** ROS 2 discovery settings, SROS 2 enforcement and a packet capture were tested in containers on 2026-12-21. The rest is source review; no robot was tested.

**Last reviewed:** 2026-12-22
