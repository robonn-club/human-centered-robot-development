# Demoing near people

Stop it without the network, and cap its speed.
{ .subtitle }

Visitors did not choose your robot's risks. Do both cards before the first person walks up.

## Test a stop that works without the network { #physical-stop }

- [ ] I did this, and the check passed.

**Why:** If the network fails or someone takes it over, a stop button in software can fail too.

**Do:**

1. Fit a button or switch that cuts power to the motors.
2. Lift the wheels off the ground. With an arm, remove the load and keep clear, because it may drop.
3. Switch off the robot's Wi-Fi, run the motors, then press the switch.

**Check:** The motors stop with the network off.

A hobby switch is not a certified emergency stop, which ISO 13850 describes. Work close to
people needs a safety assessment.

**Sources:** [ISO 13850:2015, emergency stop function](https://www.iso.org/standard/59970.html)

**More:** [Safety and security](../guides/robot-topics.md#safety)

**Not tested:** The steps depend on your robot.

## Make the robot stop when commands stop, and cap its speed { #stop-on-silence }

- [ ] I did this, and the check passed.

**Why:** If Wi-Fi drops or a program crashes, a robot can keep driving. Any node that sends
commands can also ask for full speed.

**Do:** Lift the wheels off the ground first. With `diff_drive_controller`, set these under the
controller's `ros__parameters`. The numbers are examples, so pick your own.

```yaml
cmd_vel_timeout: 0.5          # seconds
linear.x.max_velocity: 0.5    # metres per second
linear.x.min_velocity: -0.5
angular.z.max_velocity: 1.0   # radians per second
angular.z.min_velocity: -1.0
```

The timeout is 0.5 s by default, but no speed limit is set. In your own motor node or
microcontroller sketch, stop the motors when no command arrives for 0.5 s.

**Check:** Drive with your teleop, then cut the commands: switch off the laptop's Wi-Fi or the
gamepad. The wheels stop within about 1 s. A command above your limit turns them no faster.

**Sources:** [diff_drive_controller settings](https://control.ros.org/jazzy/doc/ros2_controllers/diff_drive_controller/doc/userdoc.html)

**More:** [Safety and security](../guides/robot-topics.md#safety)

**Not tested:** No motors ran. The setting names come from the controller's source code.

Cameras and microphones bring their own duties near visitors.
[Tell people what the robot records](../privacy/recording.md#recording-notice) before the demo.

---

**Last reviewed:** 2026-12-22
