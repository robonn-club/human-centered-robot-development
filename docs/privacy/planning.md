# Planning what the robot records

Know what is personal, then collect less.
{ .subtitle }

Data you never record cannot leak. Do both cards before you write the first recording script.

## Know which of your robot's data is personal { #personal-data }

- [ ] I did this, and the check passed.

**Why:** Data is personal when it can identify a person, even without a name. Faces, voices,
number plates, locations near homes and device IDs all count.

**Do:**

1. List every sensor and log: cameras, microphones, GPS, Wi-Fi or Bluetooth scans, and ROS logs.
2. Next to each, write "personal" if it can point to one person, alone or combined with other data.
3. Mark what a bystander gives away without choosing to, such as a face in the camera's view.

At home, for yourself only, the GDPR may not apply (Art. 2(2)(c)). A club demo, a university
project or a camera that films the street falls under it.

**Check:** Your list names every sensor and log, and each one says "personal" or "not personal".

**Sources:** [GDPR Art. 2 and 4(1)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) ·
[Article 29 Working Party, opinion on anonymisation (WP216)](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf)

**More:** [Robot data](../guides/robot-topics.md#data)

**Not tested:** This is a practice, not a command.

## Record only what the robot needs { #collect-less }

- [ ] I did this, and the check passed.

**Why:** The GDPR asks you to collect only the data your purpose needs, and to design for that
from the start (Art. 5(1)(c) and 25).

**Do:**

1. Write one sentence per sensor: why the robot needs it.
2. Switch off what has no sentence, such as a microphone the robot never uses.
3. Lower the camera resolution, or process images on the robot and save only the result.
4. Record only the topics you named. `ros2 bag record -a` saves every topic, camera and GPS included.

```bash
ros2 bag record --topics /cmd_vel /odom -o my_bag
```

ROS 2 Lyrical no longer accepts topic names without `--topics`. Jazzy accepts both forms.

**Check:** `ros2 bag info my_bag` lists only the topics you named.

**Sources:** [GDPR Art. 5 and 25](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) ·
[ros2 bag record](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html)

**More:** [Storing and sharing data](storing-and-sharing.md)

**Tested on:** ROS 2 Lyrical on Ubuntu 26.04 and ROS 2 Jazzy on Ubuntu 24.04, both in containers,
2026-12-22.

---

This is not legal advice. Ask the University of Bonn
[data protection officer](https://www.uni-bonn.de/en/data-protection-policy).

**Last reviewed:** 2026-12-22
