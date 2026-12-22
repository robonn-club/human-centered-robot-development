# Follow a compromise from a personal account to a robot

Personal accounts and devices can control access to robot software and services. This scenario shows how a stolen identity could reach a robot update path and why both security paths matter.

Use it as a tabletop exercise with fictional accounts and a non-actuating robot example. It does not describe a guaranteed attack path or authorize testing against real systems.

## Trace the path from identity to operation

| Step | What could happen | Guide to reduce the risk |
|---|---|---|
| Account access | A phished email or source-control account exposes project access or resets another account. | [Add a passkey or 2FA](../security/laptop.md#account-2fa) |
| Developer device | A compromised laptop exposes source, tokens, local keys, or build access. | [Secure Ubuntu](linux-ubuntu-desktop.md) and [engineering tools](secure-apps-and-tools.md) |
| Software delivery | Weak repository, build, signing, or update controls allow an unauthorized change to reach a release. | [Protect the path from source to robot](robot-topics.md#updates) |
| Robot operation | Changed software, access, or data may affect robot behavior, privacy, or availability. | [Secure ROS 2 communications](robot-topics.md#ros-2) and [protect people during response](robot-topics.md#respond) |

The path depends on the system's architecture and permissions. A personal account compromise does not automatically grant robot control; review the real trust boundaries and recovery options.

## Use the scenario to review defenses

1. List which personal and team accounts can access source control, cloud services, or release approval.
2. Check how those accounts recover access and revoke unfamiliar sessions.
3. Identify who can change code, build configuration, signing keys, and robot updates.
4. Record how the robot verifies software origin and how maintainers detect unexpected changes.
5. Name the operator who can protect people and place the robot in its approved safe state.
6. Document separate recovery steps for personal accounts, developer devices, and robot software.

Use the [SROS 2 lab](../labs/ros2-sros2-lab.md) to observe secured communication and allowed or denied topic access in an isolated environment. The lab does not test build integrity or a physical robot.

## Respond through the right recovery path

Use a trusted device to secure affected personal accounts and revoke sessions. Notify the organization or project owner if source code, build systems, or robot credentials may be exposed.

For robot incidents, the authorized operator should follow the approved safe-state process before network or power changes. Restore only from trusted sources, then validate software, permissions, and safety behavior before return to service.

**Audience:** Readers who want to connect personal cyber security with robot security.
**Scope:** A tabletop path from account or laptop compromise into robot software and recovery.
**Testing status:** Tabletop only; no attack testing or robot hardware is involved.

## Use primary sources to check the robot boundary

- [ROS 2 robotic systems threat model](https://design.ros2.org/articles/ros2_threat_model.html) explains ROS 2 assets and trust boundaries.
- [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) describes practices for protecting software build and release paths.

**Last reviewed:** 2026-12-22
