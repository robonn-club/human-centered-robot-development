# Observe ROS 2 security with Lyrical Luth demo nodes

This lab follows the ROS 2 Lyrical Luth security tutorial on Ubuntu 26.04 LTS. It creates a keystore and runs demo nodes with security enforced.

Lyrical Luth is an LTS release supported through May 2031. This lab uses no actuators and must stay separate from production robots.

The demo configures DDS-Security for authentication, encryption, and one sample topic policy. It shows an allowed topic and a denied remap, but it does not assess a real robot's permissions or inspect packets.

## Prepare an isolated ROS 2 Lyrical environment

Install ROS 2 Lyrical Luth on Ubuntu 26.04 LTS by following the official binary installation guide. The base Docker image does not include demo nodes; install the matching `ros-lyrical-demo-nodes-cpp` and `ros-lyrical-demo-nodes-py` packages or choose an installation that includes them.

For the tested Docker setup, start the pinned base image:

```bash
docker run --rm --name ros2-security-lab -it \
  ros:lyrical-ros-base-resolute@sha256:2c189bf7c3778598c7e3146caaad8a5bef6c68a35994656ba1374248e8bab65f \
  bash
```

Inside the disposable container, install the demo packages and refresh its ROS package set so installed binaries match:

```bash
apt-get update
apt-get install -y git ros-lyrical-demo-nodes-cpp ros-lyrical-demo-nodes-py
apt-get dist-upgrade -y
```

Run these package changes only in the disposable container. Its image tag and apt repository can change, so compare package versions with the table below. The native Desktop installation was not tested here.

Run the lab on a disposable computer or isolated lab network. Do not connect a robot, actuator driver, or production ROS node.

If you use Docker, run both ROS nodes in the same container and open the second shell with `docker exec -it <container> bash`. Localhost discovery does not reach another container unless a node lists it as a static peer.

Use ROS domain ID `0` in every terminal. The generated keystore permissions allow domain `0` by default, matching the upstream tutorial.

A domain ID separates discovery groups, but it does not secure or isolate a shared network. Regenerate signed permissions if you need another domain ID.

Open two terminals and source the Lyrical environment in each:

```bash
source /opt/ros/lyrical/setup.bash
```

Confirm that the demo nodes and `ros2 security` commands are available before creating the keystore.

## Create temporary identities for the demo nodes

In the first terminal, create a working directory and a keystore. The keystore contains private keys, so keep it out of source control and shared folders.

```bash
mkdir -p ~/ros2_security_lab
cd ~/ros2_security_lab
ros2 security create_keystore demo_keystore
ros2 security create_enclave demo_keystore /talker_listener/talker
ros2 security create_enclave demo_keystore /talker_listener/listener
```

## Limit both identities to the chatter topic

The upstream sample policy permits the talker and listener to use `chatter` while denying other topic names. Install Git if needed, download the policy source, and create explicit permissions for both enclaves:

```bash
git clone --branch lyrical --depth 1 https://github.com/ros2/sros2.git /tmp/sros2
ros2 security create_permission demo_keystore \
  /talker_listener/talker \
  /tmp/sros2/sros2/test/policies/sample.policy.xml
ros2 security create_permission demo_keystore \
  /talker_listener/listener \
  /tmp/sros2/sros2/test/policies/sample.policy.xml
```

Keep the sample policy tied to the Lyrical branch. Review generated permissions before applying a different policy or ROS distribution.

## Start the talker and listener with enforcement enabled

Set these variables in both terminals. Keep the domain ID at `0` so it matches the generated permissions.

```bash
export ROS_DOMAIN_ID=0
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_SECURITY_KEYSTORE="$HOME/ros2_security_lab/demo_keystore"
export ROS_SECURITY_ENABLE=true
export ROS_SECURITY_STRATEGY=Enforce
```

`Enforce` matters: without it, a node that cannot find its keys starts unprotected.

`ROS_LOCALHOST_ONLY` does nothing in Lyrical, so use `ROS_AUTOMATIC_DISCOVERY_RANGE`. It stops
accidental discovery only. A machine that lists your address in `ROS_STATIC_PEERS` can still
find unsecured nodes, so SROS 2 is what keeps it out.

Run the secured talker in the first terminal:

```bash
ros2 run demo_nodes_cpp talker --ros-args --enclave /talker_listener/talker
```

Run the secured listener in the second terminal:

```bash
ros2 run demo_nodes_py listener --ros-args --enclave /talker_listener/listener
```

The listener should display messages from the talker. This is the allowed case. If either node cannot locate its enclave, check the keystore path, enclave name, and distribution-specific instructions.

## Confirm that the policy denies a remapped topic

Stop the listener, then launch it again with its topic remapped. Keep security enforcement and localhost discovery enabled:

```bash
ros2 run demo_nodes_py listener --ros-args \
  --enclave /talker_listener/listener \
  --remap chatter:=not_chatter
```

The listener must not receive messages on `not_chatter`. The upstream tutorial expects the unauthorized reader creation to fail; check the security log for a permissions denial. Stop the process and restore the original listener command to confirm allowed communication again.

If behavior differs, stop and check the Lyrical tutorial and the selected middleware's support notes. Do not weaken the policy to make the remapped case succeed.

## Do not treat the sample policy as production-ready

The sample policy demonstrates a topic restriction, but it may not match your robot's required interfaces. Define and review permissions for each enclave before deploying SROS 2.

Test denied access and normal robot operation in simulation or controlled conditions. Do not copy lab keys, permissive policies, or test credentials into a deployed system.

## Keep the keystore private and verify the source tutorial

Delete the temporary keystore when you no longer need it. Check the directory path before removing any files.

- [ROS 2 Lyrical security tutorial](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/Introducing-ros2-security.html) provides the command flow and expected behavior.
- [ROS 2 Lyrical access-control tutorial](https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Security/Access-Controls.html) explains the sample policy and denied remap.
- [ROS 2 Lyrical installation guide](https://docs.ros.org/en/lyrical/Get-Started/Installation/Ubuntu-Install-Debs.html) covers Ubuntu binary installation and the Desktop variant.
- [ROS 2 Lyrical release notes](https://docs.ros.org/en/rolling/Releases/Release-Lyrical-Luth.html) list supported platforms and the release lifecycle.
- [ROS Docker Official Image](https://hub.docker.com/_/ros) lists the container image used for verification.
- [SROS 2 project](https://github.com/ros2/sros2) provides tools and distribution-specific instructions.

**Last reviewed:** 2026-12-21

| Environment | Result | Limits |
|---|---|---|
| ROS 2 Lyrical Luth, Ubuntu 26.04.1 LTS, `ros:lyrical-ros-base-resolute@sha256:2c189bf7c3778598c7e3146caaad8a5bef6c68a35994656ba1374248e8bab65f`, Fast DDS default, `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` | Allowed `chatter` worked; the remapped listener was denied. A second container without keys, listing the talker as a static peer, received nothing; without SROS 2 it received messages. | Demo packages: C++ `0.37.11-1resolute.20261215.233201`, Python `0.37.11-1resolute.20261215.230114`. Verification installed demo packages, refreshed the ROS package set, then ran ROS locally in a disposable container. |
| Native Ubuntu Desktop installation | Not tested | Follow the ROS binary installation guide and install the demo nodes. |
| Other ROS distributions, middleware, or cross-machine networking | Not tested | Recheck the relevant distribution and middleware documentation. |

The test ran after package setup in a disposable container; a fresh base image lacks demo nodes and its mutable apt source can change package versions. Do not treat this lab as production validation. Test policies and normal robot operation in simulation or controlled conditions before deployment.
