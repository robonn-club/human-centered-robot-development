# Supported updates and careful access control form a sound Ubuntu baseline

This guide covers Ubuntu 26.04 LTS Desktop for personal and development computers. Keep the system supported, protect data at rest, and expose only services you need.

Commands and settings can change between Ubuntu releases. Read the linked release documentation before applying commands to another version.

## Confirm support and install updates first

Ubuntu 26.04 LTS receives standard security maintenance through May 2031. Support can differ by package and repository, so keep the release and package sources in view.

Use **Software Updater** to install available updates. For terminal users, run these commands separately:

```bash
sudo apt update
sudo apt full-upgrade
```

Review the proposed changes before confirming. Reboot when the system requests it, especially after kernel updates.

Ubuntu installs security updates automatically through `unattended-upgrades` by default. Configuration controls vary by release, so check the current Ubuntu documentation before changing them.

## Protect files if the computer is lost

Enable full-disk encryption during installation when the installer and hardware support it. Store any recovery key away from the computer and test that you can retrieve it.

Encryption protects data when a powered-off device is lost. It does not protect files from malware or someone using your unlocked session.

Keep a separate backup of important files. Restore a sample file periodically and retain access to any backup encryption keys.

## Use a standard account for daily work

Keep your everyday account separate from administrator tasks. Use `sudo` only when a specific change needs elevated privileges, and read the command before approving it.

Avoid copying commands from untrusted posts into a terminal. A command can delete data, change permissions, or install software before its effect becomes clear.

## Limit incoming network access to services you use

Ubuntu's UFW firewall is available but may be disabled. Check its state and review active network services before changing firewall rules:

```bash
sudo ufw status verbose
sudo ss -tulpn
```

If you do not need inbound connections, UFW can block them while allowing outgoing connections. First check whether file sharing, printing, remote access, or development tools need local network traffic.

After checking those services, you can use this simple desktop profile:

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw enable
sudo ufw status verbose
```

This profile can interrupt SSH, file sharing, printing, or device discovery. Do not enable it remotely until you confirm that the rules preserve your access.

To turn UFW off, run `sudo ufw disable`. This stops the firewall but leaves its saved rules in place.

## Keep remote administration off unless you need it

Do not install or enable an SSH server just for convenience. If you need SSH, use key-based authentication, restrict who can connect, and keep the service updated.

Test a new SSH configuration in a second session before closing the session that already works. Keep local recovery access available.

## Check that application confinement remains active

Ubuntu uses AppArmor to restrict application access. You can inspect its current status with:

```bash
sudo aa-status
```

Treat denial messages as evidence to investigate, not as a reason to disable AppArmor. A profile change can weaken isolation or stop an application from working.

## Install software from sources you can verify

Prefer Ubuntu's configured repositories and trusted application stores. Before adding a repository, check who maintains it and how it receives security updates.

Remove software you no longer use, especially remote-access tools and network-facing services. Fewer services mean fewer paths to maintain.

## Check current Ubuntu sources for release-specific settings

If you suspect compromise, follow [Something is wrong](../security/something-wrong.md) before restoring data or changing system settings.

- [Ubuntu 26.04 LTS lifecycle](https://ubuntu.com/about/release-cycle) lists the current maintenance period.
- [Ubuntu security suggestions](https://ubuntu.com/server/docs/explanation/security/security_suggestions/) covers access control, firewalls, SSH, and application confinement.
- [Ubuntu security updates](https://documentation.ubuntu.com/security/security-updates/) explains update coverage and automatic updates.
- [Ubuntu automatic updates](https://ubuntu.com/os/docs/latest/how-to/software/updates/automatic-updates/) documents current configuration behavior.
- [Ubuntu AppArmor guide](https://ubuntu.com/server/docs/how-to/security/apparmor/) explains profiles and enforcement.
- [Ubuntu firewall guide](https://ubuntu.com/server/docs/how-to/security/firewalls/) documents UFW behavior and commands.
- [Ubuntu 26.04 release notes](https://documentation.ubuntu.com/release-notes/26.04/) document release-specific changes.

**Audience:** People securing Ubuntu Desktop 26.04 LTS.
**Scope:** Updates, accounts, disk encryption, AppArmor, network services, and backups.
**Testing status:** Commands were not tested on Ubuntu 26.04; validate them on a disposable system.

**Last reviewed:** 2026-12-09
**Tested on:** No local Ubuntu system; review commands on a disposable Ubuntu 26.04 LTS machine before labeling them tested.
