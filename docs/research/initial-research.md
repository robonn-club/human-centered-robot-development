# The repository should teach practical protection across four connected areas

People need clear steps for accounts and devices, while engineers need controls for Linux, robots, and AI systems. The first guides should name their audience, platform, and limits.

**Research started:** 2026-12-09
**Note:** This record predates the 2026-12-22 cut. Several guides it names were removed or merged;
see the [project plan](project-plan.md).
**Project description:** “Security for you and your robot.”

## Personal guidance should begin with account access and recovery

CISA's Secure Our World campaign highlights passwords, multifactor authentication, software updates, and phishing. FTC guidance explains multifactor methods and ways to respond to phishing.

These sources support a short first checklist. The checklist should also include account recovery and tested backups so readers can restore access after loss.

Sources: [CISA Secure Our World](https://www.cisa.gov/secure-our-world), [FTC two-factor authentication](https://consumer.ftc.gov/articles/use-two-factor-authentication-protect-your-accounts), [FTC phishing guidance](https://consumer.ftc.gov/consumer-alerts/2025/04/protect-yourself-phishing-scams), [BSI password recommendations](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/digitaler_Verbraucherschutz/Beirat_DVS/Handlungsempfehlung_Sicherheit_Passwoerter.pdf?__blob=publicationFile&v=4#page=6).

## Phone guidance needs separate steps for iPhone and Android

Both platforms need a strong screen lock, current software, a protected account, permission review, and lost-device recovery. Apple's Stolen Device Protection and Safety Check add iPhone-specific protections; Google's Find Hub and Play Protect support Android recovery and app checks.

Number theft can bypass SMS-based account recovery. CISA recommends a carrier-account PIN and multifactor authentication where available, while the FTC advises contacting the carrier and securing accounts after a SIM swap.

Android update schedules and settings vary by manufacturer and carrier. Apple updates also depend on device compatibility, so the phone guide points readers to current vendor instructions instead of promising identical menus.

Sources: [Apple Stolen Device Protection](https://support.apple.com/en-us/120340), [Apple Safety Check](https://support.apple.com/en-euro/guide/iphone/iph42f0b2d53/27/ios/27), [Apple lost-device guidance](https://support.apple.com/en-us/101593), [Google Find Hub](https://support.google.com/accounts/answer/6160491?hl=en), [Google Android update status](https://support.google.com/android/answer/7680439), [Google Play Protect](https://support.google.com/android/answer/2812853), [Google Pixel update schedules](https://support.google.com/pixelphone/answer/4457705), [CISA mobile communications guidance](https://www.cisa.gov/sites/default/files/2024-12/guidance-mobile-communications-best-practices.pdf), [FTC SIM-swap guidance](https://consumer.ftc.gov/consumer-alerts/2019/10/sim-swap-scams-how-protect-yourself).

## Desktop guidance must account for operating-system support dates

On 2026-12-21, Windows left the guide, which now covers Linux and macOS. This note keeps the
earlier research.

The repository now covers Windows and macOS alongside Ubuntu Desktop. Microsoft ended standard Windows 10 support on 2025-10-14; eligible consumer devices enrolled in Extended Security Updates can receive critical and important updates through 2027-10-12.

Windows 11 support depends on its version and edition. Apple recommends the latest macOS version compatible with each Mac model.

Sources: [Microsoft Windows 10 support notice](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-10-support-has-ended-on-october-14-2025), [Microsoft Windows 10 Extended Security Updates](https://www.microsoft.com/en-us/windows/extended-security-updates), [Windows 11 release health](https://learn.microsoft.com/en-us/windows/release-health/), [Apple macOS update guidance](https://support.apple.com/en-us/108382), [Google Pixel update schedules](https://support.google.com/pixelphone/answer/4457705).

## A secure home network starts with the router

The router controls the path between home devices and the internet. FTC and BSI guidance recommends unique router credentials, current firmware, WPA2 or WPA3 encryption, and a guest network for visitors or lower-trust devices.

Router menus and guest-network isolation vary by model. The home-network guide directs readers to their provider's instructions and avoids advanced configuration that could interrupt connectivity.

Sources: [FTC home Wi-Fi guidance](https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network), [FTC connected-device guidance](https://consumer.ftc.gov/articles/securing-your-internet-connected-devices-home), [BSI guest-network instructions](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/Broschueren/Wegweiser_Checklisten_Flyer/SfS-Anleitung_Gaeste_WLAN.pdf?__blob=publicationFile&v=9), [BSI IoT security checklist](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/Broschueren/Wegweiser_Checklisten_Flyer/Brosch_A6_Internet_der_Dinge.pdf?__blob=publicationFile&v=5).

## Tool recommendations should balance user experience with operational fit

Signal offers end-to-end encrypted messaging, while its optional usernames and phone-number settings affect how contacts discover users. Proton Mail encrypts message contents differently depending on recipients, and normal email metadata remains visible.

Brave and Firefox provide built-in tracking protections. Bitwarden offers synced encrypted vaults, while KeePassXC keeps the user responsible for database synchronization and backups.

Robotics engineers also need vendor-supported ROS and Ubuntu versions, protected source control, restricted remote access, tested backups, and safe simulation. Optional scanners can help, but their releases and CI integrations also require verification.

The core ROS workbench should include command-line inspection, RViz2 visualization, and rosbag2 recording and replay. Add Nav2 for mobile navigation or MoveIt 2 for manipulation when the robot needs those capabilities.

Mechanical and electronics teams may also need CAD and PCB tools. Choose these by file interoperability, vendor support, and data-handling policy; review scripts and add-ons before running them.

micro-ROS can connect supported microcontrollers to ROS 2, but its setup project states that it is not ready for production use. Match every package to the robot's ROS release, controller, and vendor support.

In March 2026, malicious Trivy releases and action tags were published after a supply-chain compromise. This incident shows why CI tools should be pinned to reviewed immutable revisions and checked against current advisories.

Sources: [Signal support](https://support.signal.org/hc/en-us/articles/360007320391-Is-it-private-Can-I-trust-it), [Proton Mail encryption](https://proton.me/support/proton-mail-encryption-explained), [Brave Shields](https://brave.com/shields/), [Firefox tracking protection](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop), [Bitwarden security architecture](https://bitwarden.com/help/bitwarden-security-white-paper/), [ROS 2 security tutorial](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/Introducing-ros2-security.html), [RViz2 package overview](https://index.ros.org/p/rviz2/), [rosbag2](https://github.com/ros2/rosbag2), [Nav2 documentation](https://docs.nav2.org/), [MoveIt](https://moveit.ai/), [FreeCAD](https://www.freecad.org/download/), [KiCad 10.0 documentation](https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html), [micro-ROS setup](https://github.com/micro-ROS/micro_ros_setup), [GitHub action pinning guidance](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions), [Trivy security advisory](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23).

## Ubuntu Desktop offers a defined first Linux scope

Ubuntu 26.04 LTS is the current long-term support release. Ubuntu lists standard security maintenance through May 2031, while package coverage varies by repository.

The security guide should cover updates, user privileges, disk encryption, AppArmor, network services, and backups. It should distinguish beginner steps from advanced firewall and SSH changes.

Every command sequence must name its release and include checks before changes. A firewall or remote-access change can disrupt local services or cut off administration.

Sources: [Ubuntu release lifecycle](https://ubuntu.com/about/release-cycle), [Ubuntu security updates](https://documentation.ubuntu.com/security/security-updates/), [Ubuntu AppArmor](https://ubuntu.com/server/docs/how-to/security/apparmor/), [Ubuntu firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/).

## A test on 2026-12-21 changed the Wi-Fi advice

`ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` blocked a stranger with default settings. A stranger
that listed the robot's address still read its topics and sent it commands.

A firewall on the robot and SROS 2 each blocked both. `ROS_LOCALHOST_ONLY` had no effect in
ROS 2 Lyrical. The firewall also dropped lidar and micro-ROS packets until each device was
allowed, so the card now says how. The test used containers on one Docker network, not Wi-Fi hardware.

Source: [ROS 2 discovery settings](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Improved-Dynamic-Discovery.html).

## Robot guidance must protect behavior as well as information

Robots connect software to sensors and actuators. A security failure can expose data, interrupt a task, alter behavior, or create physical risk.

ROS 2 design guidance describes DDS-Security and SROS 2 controls for authentication, access control, and cryptographic protection. ROS 2 security needs configuration and does not cover every operating-system, physical, supply-chain, or functional-safety risk.

Start with a threat model, then teach least-privilege node policies and secure deployment. Test security changes in simulation or controlled conditions before operating around people.

Sources: [ROS 2 DDS-Security design](https://design.ros2.org/articles/ros2_dds_security.html), [ROS 2 threat model](https://design.ros2.org/articles/ros2_threat_model.html), [SROS 2 tools and tutorials](https://github.com/ros2/sros2).

## AI guidance needs separate system and operator tracks

“AI world defenses” can mean securing AI applications or using AI in defensive operations. Separate those topics so readers can see which risks and controls apply to each.

NIST's Generative AI Profile supports risk management across design, development, use, and evaluation. OWASP's 2026 LLM guidance covers prompt injection, sensitive information disclosure, excessive agency, and related application risks.

For AI systems, limit tools, permissions, and data access; validate outputs; and keep consequential actions under human approval. For defensive AI use, protect submitted data and verify findings against evidence.

Sources: [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence), [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/), [OWASP prompt injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), [OWASP excessive agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/).

## A lifecycle framework keeps the guides focused on recovery

NIST Cybersecurity Framework 2.0 groups risk work into Govern, Identify, Protect, Detect, Respond, and Recover. It is an organizational framework, not a personal checklist.

Use the functions as a coverage check. Each guide should help readers identify assets, choose protection, recognize failure, respond, and restore service.

Source: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

## The guide set covers the six NIST functions at an introductory level

Use the six NIST functions to find missing material. NIST designed CSF 2.0 for organizations, so this mapping checks editorial coverage rather than certifying personal security.

| Function | Current material |
|---|---|
| Govern | The threat-model template records purpose, scope, owners, assumptions, and decisions. |
| Identify | The threat-model template lists assets, participants, entry points, and likely unwanted events. |
| Protect | Personal, phone, desktop, home-network, Ubuntu, ROS 2, and AI guides recommend risk controls. |
| Detect | Risk-awareness and personal-security guides describe warning signs and account reviews. |
| Respond | The incident-response guide covers containment, evidence, and account recovery. |
| Recover | Personal-security and incident-response guides cover backups, restoration, and return to service. |

This repository offers individual security steps and engineering introductions, not a complete organizational security program. Its robot and AI guidance cannot replace platform-specific review or operational testing.

## Several technical steps still need local verification

The Ubuntu guide has release-specific commands that have not been tested on Ubuntu 26.04. ROS 2 Lyrical secured communication and remapped-topic denial passed in a disposable Ubuntu 26.04.1 Docker container.

Review current vendor guidance before recommending version-specific settings. Record the platform and release tested whenever maintainers verify a command sequence.

## The first guide set can turn research into usable steps

The repository has fifteen guide pages plus an index, covering accounts, devices, app choices, networks, incidents, Linux, ROS 2, AI, risk awareness, and threat modeling.

A non-actuating SROS 2 lab follows the upstream topic policy example. On 2026-12-19, the allowed `chatter` listener received messages and the remapped listener received none. The test used the pinned ROS base image digest and recorded the demo package versions.

The guides name their scope and review date. The Ubuntu command examples have not been tested on a local Ubuntu installation, so the guide says so explicitly.

## Recommended choices keep the first edition focused

- Serve the student or hobby robot builder first (decided 2026-12-21), with other guides behind the checklist.
- Keep the repository educational and add isolated labs only when maintainers can verify them.
- Add another Linux distribution or robot platform only when readers have a clear need.
- Add AI labs only after selecting a specific workflow and safe test environment.
- Add scripts or tools only when maintainers can name an owner and test process.

The [implementation plan](project-plan.md) turns these choices into review and verification steps. Revisit them when maintainers or readers identify a concrete gap.

**Last reviewed:** 2026-12-19
