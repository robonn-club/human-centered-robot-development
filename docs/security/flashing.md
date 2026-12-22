# Flashing the robot

Make it yours before others can reach it.
{ .subtitle }

A fresh image often carries logins that other people know. Change them, update the robot, and
keep your own keys off it.

## Replace logins that came with the image { #default-logins }

- [ ] I did this, and the check passed.

**Why:** Anyone with the same image knows its user names and passwords.

**Do:** On the robot, change your password, then list every account that can sign in.

```bash
passwd
awk -F: '$7 ~ /sh$/ {print $1}' /etc/passwd
```

Lock the password of any account you do not use. Never lock the account you are signed in with.
Locking a password leaves SSH keys working, so also delete that account's `authorized_keys` file.

```bash
sudo passwd -l olduser
```

If you flash with Raspberry Pi Imager, set your own user name there, before the first boot.

**Check:** You recognise every account in the list, and the old image password no longer works.

**Sources:** [Raspberry Pi Imager](https://www.raspberrypi.com/documentation/computers/imager.html)

**More:** [ROS 2 in depth](../guides/robot-topics.md#ros-2)

**Tested on:** Ubuntu 26.04 container, 2026-12-21. Raspberry Pi Imager was not tested.

## Use SSH keys and turn off password sign-in { #ssh-keys-only }

- [ ] I did this, and the check passed.

**Why:** While passwords work, anyone on the network can keep guessing them.

**Do:** Copy your key to the robot from your laptop. Replace `you@robot.local` with your own.

```bash
ssh-copy-id you@robot.local
```

Confirm that `ssh you@robot.local` signs you in without the account password. Then, on the
robot, turn password sign-in off, and keep this session open until a new one works.

```bash
printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\n' | sudo tee /etc/ssh/sshd_config.d/00-keys-only.conf
sudo sshd -t && sudo systemctl restart ssh
```

The `00-` matters. SSH keeps the first value it reads, and some images ship a
`50-cloud-init.conf` that allows passwords.

**Check:** The first command, on the robot, prints `passwordauthentication no`. The second,
on your laptop, ends in `Permission denied (publickey)`. The third still signs you in.

```bash
sudo sshd -T | grep -i passwordauthentication
ssh -o PubkeyAuthentication=no you@robot.local
ssh you@robot.local
```

**Sources:** [sshd_config manual](https://man.openbsd.org/sshd_config)

**More:** [Apps and tools](../guides/secure-apps-and-tools.md)

**Tested on:** Ubuntu 26.04 containers, 2026-12-21. The restart command was not tested.

## Install security updates before the robot leaves your desk { #updates }

- [ ] I did this, and the check passed.

**Why:** Attackers use known flaws, and updates close them.

**Do:** Run this on the robot and on your Linux laptop. On a Mac, update in System Settings.

```bash
sudo apt update
sudo apt full-upgrade
```

Read the output of the first command. A signature or key error means that source gets no
updates.

Then check that your ROS 2 release still gets updates:

| ROS 2 release | Updates end |
|---|---|
| Humble | May 2027 |
| Jazzy | May 2029 |
| Lyrical | May 2031 |
| Kilted | Ended on 2026-11-30 |

Update well before a demo, then test motion with the wheels off the ground. On a Jetson or a
vendor image, follow the vendor's update steps.

**Check:** The first command lists no packages, though Ubuntu may hold a few back for a gradual
rollout. If the second command finds its file, reboot.

```bash
apt list --upgradable
ls /var/run/reboot-required
```

**Sources:** [ROS 2 releases](https://docs.ros.org/en/lyrical/Releases.html) ·
[Ubuntu automatic updates](https://documentation.ubuntu.com/server/how-to/software/automatic-updates/)

**More:** [Ubuntu Desktop](../guides/linux-ubuntu-desktop.md)

**Tested on:** Ubuntu 26.04 and 24.04 containers, 2026-12-21. No robot, Jetson or Mac was
updated.

## Keep your own keys and passwords off the robot { #own-keys }

- [ ] I did this, and the check passed.

**Why:** Whoever takes the robot's storage, or breaks into it, gets the secrets on it.

**Do:**

1. Give the robot a read-only deploy key for each repository it needs, instead of your key.
2. Do not connect with `ssh -A`. It lets the robot use your key while you are connected.
3. Keep your university (eduroam) login off the robot. Wi-Fi settings store that password on disk.

**Check:** On the robot, the only private key listed is a deploy key. `ls` reports both files
missing, and the last command prints nothing.

```bash
grep -l "PRIVATE KEY" ~/.ssh/*
ls ~/.git-credentials ~/.netrc
sudo grep -rl "identity" /etc/netplan /etc/NetworkManager/system-connections /etc/wpa_supplicant 2>/dev/null
```

On your laptop, this prints `forwardagent no`:

```bash
ssh -G you@robot.local | grep -i forwardagent
```

**Sources:** [GitHub deploy keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys) ·
[SSH agent forwarding](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/using-ssh-agent-forwarding) ·
[Netplan Wi-Fi settings](https://netplan.readthedocs.io/en/stable/netplan-yaml/)

**More:** [Apps and tools](../guides/secure-apps-and-tools.md)

**Tested on:** Ubuntu 26.04 container, 2026-12-21. The login search used made-up Wi-Fi settings.

---

**Last reviewed:** 2026-12-21
