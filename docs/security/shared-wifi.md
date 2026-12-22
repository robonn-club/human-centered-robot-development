# Joining shared Wi-Fi

Close the robot to other machines.
{ .subtitle }

By default, ROS 2 looks for every machine on the same network. In our container test, a second
machine read a robot's topics and sent it commands without any password.

!!! warning "Three ROS settings do not lock anyone out"

    - `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` stops accidental cross-talk only. A machine
      that lists your robot's address in `ROS_STATIC_PEERS` still got through in our test.
    - `ROS_LOCALHOST_ONLY` does nothing in ROS 2 Lyrical. On Jazzy, it stops default
      discovery only.
    - `ROS_DOMAIN_ID` is not a password. Anyone who picks the same number can read your topics.

## Block other machines with the robot's firewall { #firewall }

- [ ] I did this, and the check passed.

**Why:** Anyone on the same Wi-Fi who runs ROS 2 can read your robot's topics and command it.

!!! danger "A firewall can cut off your sensors"

    It blocks a network lidar, camera or micro-ROS board until you allow it. Keep the wheels
    off the ground until every sensor topic arrives again.

**Do:** First run the check below from a second computer, so you know it can see the robot.
Then, on the robot, allow SSH and turn the firewall on.

```bash
sudo apt install ufw
sudo ufw allow ssh
sudo ufw enable
```

Allow each device that must reach the robot. Use each device's own address, which `ip -4 addr`
shows on a Linux machine.

```bash
sudo ufw allow from 192.168.1.23                              # your laptop
sudo ufw allow from 192.168.1.201                             # a network lidar or camera
sudo ufw allow from 192.168.1.50 to any port 8888 proto udp   # a micro-ROS board
```

Never open a port to everyone, for example with `sudo ufw allow 8888/udp`. In our test, that
let a stranger reach the micro-ROS port.

Give a Linux laptop the same firewall, and allow only the robot there. In our test, a stranger
drove a firewalled robot through a node on an open laptop.

```bash
sudo ufw allow from 192.168.1.10   # the robot
sudo ufw enable
```

On a Mac, turn on the built-in firewall. We have not tested it with ROS 2.

Finally, reboot the robot. A machine that was already connected can keep reading for a while.

**Check:** Run this before and after, on a computer you did not allow. Use the robot's address
and its `ROS_DOMAIN_ID`.

```bash
export ROS_STATIC_PEERS=192.168.1.10
ros2 topic list --no-daemon --spin-time 5
```

Before, the robot's topics appear. After, they are gone. If they never appeared, this test
proves nothing.

Then confirm on the robot that every sensor still publishes, for example:

```bash
ros2 topic hz /scan
```

**Limits:**

- An address rule does not prove identity. [SROS 2](../labs/ros2-sros2-lab.md) does.
- Without SROS 2, ROS 2 traffic is not encrypted. Anyone who captures your Wi-Fi can read it.
- Ports that Docker publishes can bypass this firewall.
- Web panels and other services are blocked too, until you allow their ports.

**Sources:** [ROS 2 discovery settings](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Improved-Dynamic-Discovery.html) ·
[Ubuntu firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/) ·
[Docker and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/)

**More:** [ROS 2 in depth](../guides/robot-topics.md#ros-2)

**Tested on:** ROS 2 Lyrical, Fast DDS, Ubuntu 26.04 containers on one Docker network,
2026-12-21. Reboot, real Wi-Fi and real sensors were not tested.

## See what else the robot exposes { #open-ports }

- [ ] I did this, and the check passed.

**Why:** Web panels, camera streams and rosbridge can listen to everyone without you noticing.

**Do:** On the robot, list the services that are waiting for connections.

```bash
sudo ss -tulpn
```

**Check:** Read the `Local Address` column, and stop every service you do not use.

- Starts with `127.` or `[::1]`: only the robot itself can reach it.
- Anything else, such as `0.0.0.0`, `[::]` or `*`: the network can reach it, unless the
  firewall blocks it.

rosbridge asks for no password by default, and uses port 9090. In our test, a stranger without
ROS commanded the robot through it until the firewall was on.

Vendor robots can ship with remote access you did not set up. Researchers found such a hidden
service on the Unitree Go1. Never forward a port from your router to the robot.

**Sources:** [ss manual](https://man7.org/linux/man-pages/man8/ss.8.html) ·
[rosbridge](https://github.com/RobotWebTools/rosbridge_suite) ·
[CVE-2025-2894 on the Unitree Go1](https://nvd.nist.gov/vuln/detail/CVE-2025-2894)

**More:** [Apps and tools](../guides/secure-apps-and-tools.md)

**Tested on:** `ss` and rosbridge in Ubuntu 26.04 containers, 2026-12-21.

---

**Last reviewed:** 2026-12-21
