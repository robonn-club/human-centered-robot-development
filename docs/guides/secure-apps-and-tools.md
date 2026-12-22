# A small supported toolset can make personal and robotics work safer

For personal use, start with Signal, Proton Mail, Brave or Firefox, a password manager, and passkeys. For engineering work, use approved work accounts, ROS tools, restricted remote access, protected Git workflows, and tested backups.

Keep personal accounts separate from work systems. A privacy-focused app does not replace an organization's access policies, shared secret storage, or engineering records.

## Personal apps make secure defaults easier to use

| Need | Starting choice | What to know |
|---|---|---|
| Private messaging | Signal | Messages and calls are end-to-end encrypted. Phone-number privacy settings and usernames can limit what contacts see. Registration still requires a phone number. |
| Personal email | Proton Mail | Proton-to-Proton mail is end-to-end encrypted. Use password-protected messages or PGP for outside recipients, and share passwords separately. Standard email headers and routing data are not end-to-end encrypted. |
| Web browser | Brave or Firefox | Both offer tracker protections by default. Choose one, keep it updated, and install only extensions you need. |
| Password manager | Bitwarden; KeePassXC for local databases | Bitwarden syncs encrypted vaults across devices. KeePassXC stores an encrypted database that you must back up and sync. |
| Account sign-in | Passkeys or FIDO security keys | Passkeys resist phishing. Keep a second sign-in method or spare key and save recovery codes separately. |

Use your employer's email, messaging, and password-management systems for work data. Keep robot credentials and shared service accounts in an approved team secret store.

Bitwarden cannot reset a forgotten master password, and its recovery code does not help with that. The code only gets you in after you lose your two-step login.

Store the master password somewhere safe, or set up emergency access if your plan includes it.

## A robotics workstation needs controls from development through deployment

- **Choose supported software:** Match Ubuntu and ROS 2 releases to the robot vendor's support matrix. This repository's lab covers ROS 2 Lyrical on Ubuntu 26.04, not every robot.
- **Build with ROS tools:** Use the distribution's supported `colcon` and `rosdep` packages. Review dependency sources before installing packages with administrator privileges.
- **Choose an editor carefully:** VS Code is optional. Microsoft archived its ROS extension, so use a maintained one such as [Robotics Development Extensions for ROS 2](https://github.com/Ranch-Hand-Robotics/rde-ros-2). Review each extension's publisher, access, and telemetry.
- **Inspect and replay ROS data:** Use the ROS 2 command line and RViz2 to inspect systems and visualize robot state. Use rosbag2 to record selected topics and replay test data; recordings can contain sensitive sensor data.
- **Add tools for the robot's job:** Nav2 supports mobile robot navigation, while MoveIt 2 supports manipulation and motion planning. Check the selected ROS release, robot vendor, and controller compatibility before adopting either.
- **Design mechanical and electronic parts:** FreeCAD is an open-source parametric 3D modeler, and KiCad supports schematic and PCB design. Match file formats to the team's workflow and review scripts or add-ons before running them.
- **Use supported firmware tools:** Follow the board vendor's toolchain and release process. micro-ROS can connect supported microcontrollers to ROS 2, but its setup project says it is not ready for production use.
- **Protect source and CI:** Use your organization's GitHub, GitLab, or other managed host. Require strong sign-in, protect release branches, review changes, and enable secret scanning where available.
- **Keep secrets out of Git:** Use a team-managed secret store for deployment credentials. GitHub push protection and GitLab secret detection can catch some accidental leaks.
- **Restrict remote access:** Use OpenSSH through an organization VPN or a restricted overlay such as Tailscale. Apply user and device access rules, and never expose ROS discovery directly to the internet.
- **Reduce build privileges:** Use rootless Docker when the ROS workflow supports it. Run unknown images in disposable environments and grant containers only the files and devices they need.
- **Test without actuators:** Use Gazebo and the [SROS 2 lab](../labs/ros2-sros2-lab.md) to explore behavior before testing real hardware. Simulation does not replace functional-safety validation.
- **Inspect network traffic carefully:** Wireshark can help diagnose ROS communication. Packet captures may contain sensor data, credentials, or personal information.
- **Back up engineering work:** Restic can encrypt backup contents before storage. Keep its repository password separately, maintain an offline or immutable copy, and test restoration.
- **Use AI tools under policy:** Apply the [AI section of the robot guide](robot-topics.md#ai) before sending code, robot logs, designs, or credentials to an AI service.

## Security scanners need careful handling too

Enable your Git host's dependency and secret alerts when available. Add a local scanner such as Gitleaks if the team can maintain its version and rules.

Gitleaks describes itself as feature complete and focused on security fixes. Check its maintenance status before standardizing it across a team.

Trivy can scan container images and filesystems for vulnerabilities and secrets. In March 2026, malicious Trivy releases and CI action tags were published after a supply-chain compromise. Check the current advisory, verify releases, and pin CI actions to full commit SHAs.

Scanners only report issues they recognize in supported packages. Review ROS, operating-system, firmware, and vendor advisories directly, and treat scan results as evidence rather than proof of safety.

## Choose tools by support, recovery, and workflow fit

Install apps from official stores, distribution repositories, or vendor sites. Prefer automatic updates and review the publisher before adding browser or editor extensions.

For personal use, prioritize easy recovery and supported devices. For team systems, follow the employer's approved services, retention rules, and access controls.

## Primary references

- [Signal privacy and usernames](https://support.signal.org/hc/en-us/articles/6712070553754-Phone-Number-Privacy-and-Usernames) describes phone-number visibility and username settings.
- [Signal encryption](https://support.signal.org/hc/en-us/articles/360007320391-Is-it-private-Can-I-trust-it) explains end-to-end encryption for conversations.
- [Proton Mail encryption](https://proton.me/support/proton-mail-encryption-explained) explains message encryption between Proton accounts and outside providers.
- [Brave Shields](https://brave.com/shields/) describes built-in tracker protections.
- [Firefox Enhanced Tracking Protection](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop) documents default and stricter privacy settings.
- [Bitwarden security architecture](https://bitwarden.com/help/bitwarden-security-white-paper/) describes vault encryption and account protections.
- [Bitwarden recovery guidance](https://bitwarden.com/help/forgot-master-password/) explains recovery limits for lost master passwords.
- [Bitwarden recovery code](https://bitwarden.com/help/two-step-recovery-code/) explains what the code does.
- [FIDO Alliance passkeys](https://fidoalliance.org/passkeys/) describes passkeys and security keys.
- [ROS 2 Ubuntu installation](https://docs.ros.org/en/lyrical/Get-Started/Installation/Ubuntu-Install-Debs.html) lists installation steps for the named distribution.
- [ROS 2 security tutorial](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/Introducing-ros2-security.html) demonstrates SROS 2 security configuration.
- [ROS 2 Gazebo integration](https://docs.ros.org/en/lyrical/Integrations-and-related/Simulators/Gazebo/Gazebo.html) explains simulation support and setup.
- [RViz2 package overview](https://index.ros.org/p/rviz2/) links to the ROS 2 visualization tool.
- [rosbag2](https://github.com/ros2/rosbag2) documents recording and playback of ROS 2 communications.
- [Nav2 documentation](https://docs.nav2.org/) describes the ROS 2 navigation framework and its distribution support.
- [MoveIt documentation](https://moveit.ai/) describes motion planning and manipulation support across ROS releases.
- [FreeCAD downloads](https://www.freecad.org/download/) provide the official parametric 3D modeling application.
- [KiCad 10.0 documentation](https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html) introduces schematic and printed-circuit-board design.
- [micro-ROS setup](https://github.com/micro-ROS/micro_ros_setup) lists supported platforms and states its production-readiness limitation.
- [Robotics Development Extensions for ROS 2](https://github.com/Ranch-Hand-Robotics/rde-ros-2) is a maintained VS Code extension for ROS 2.
- [GitHub push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) explains secret blocking and availability.
- [GitLab secret detection](https://docs.gitlab.com/user/application_security/secret_detection/) documents secret-scanning options.
- [GitHub guidance for pinning CI actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) explains full commit-SHA pinning.
- [OpenSSH `ssh-keygen` manual](https://man.openbsd.org/ssh-keygen) describes key-generation options.
- [Tailscale access control](https://tailscale.com/docs/features/access-control) explains device and user permissions.
- [Docker rootless mode](https://docs.docker.com/engine/security/rootless/) describes running Docker without root privileges.
- [Gitleaks](https://github.com/gitleaks/gitleaks) documents local secret scanning for repositories and files.
- [Trivy secret scanning](https://trivy.dev/docs/latest/guide/scanner/secret/) describes filesystem and image scanning.
- [Trivy security advisory](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23) records the 2026 supply-chain compromise.
- [Restic design](https://github.com/restic/restic/blob/master/doc/design.rst) describes encrypted backups and their limitations.
- [Wireshark](https://www.wireshark.org/) provides network analysis tools and documentation.

**Audience:** People choosing personal or robotics development applications and tools.
**Scope:** Software trust, credentials, developer services, backups, and security utilities.
**Testing status:** Source review only; tools were not benchmarked or configured.

**Last reviewed:** 2026-12-21
