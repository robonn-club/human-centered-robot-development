# Storing and sharing data

Limit who reads it, and clean it before it leaves.
{ .subtitle }

Recordings leak from shared folders, photo metadata and forgotten topics. Do the first card when
you save data, and the other three before you share it.

## Set a delete date and limit who can read it { #delete-date }

- [ ] I did this, and the check passed.

**Why:** The GDPR lets you keep personal data only as long as its purpose needs, and asks you to
secure it (Art. 5(1)(e) and 32).

**Do:**

1. Keep the recordings of one project in one folder.
2. Add a `README.md` to that folder: what it holds, why, who may read it, and the delete date.
3. Store the folder on an [encrypted disk](../security/laptop.md#disk-encryption) or on
   university storage.
4. Share it with named people only. Do not use "anyone with the link".
5. Put the delete date in your calendar, and delete every copy on that date.

**Check:** Every folder of recordings has a README with a delete date. A shared link asks for a
sign-in when you open it in a private browser window.

**Sources:** [GDPR Art. 5 and 32](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)

**More:** [Apps and tools](../guides/secure-apps-and-tools.md)

**Not tested:** This is a practice, not a command.

## Blur faces before you share pictures { #blur-faces }

- [ ] I did this, and the check passed.

**Why:** A face identifies a person, even when the file carries no name.

**Do:** Install [deface](https://github.com/ORB-HD/deface) in its own environment, then blur
photos and videos. It runs on your computer, so the pictures never leave it.

```bash
python3 -m venv ~/deface
~/deface/bin/pip install deface
~/deface/bin/deface photo.jpg -o photo_blurred.jpg
~/deface/bin/deface video.mp4
```

The video command writes `video_anonymized.mp4`. deface finds faces only. Blur number plates,
screens and name badges yourself in an image editor.

**Check:** Look at every photo, and watch every video once. You see no recognisable face,
number plate, screen or name badge.

**Sources:** [deface](https://github.com/ORB-HD/deface) ·
[Article 29 Working Party, opinion on anonymisation (WP216)](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf)

**More:** [Strip location and audio](#strip-metadata)

**Tested on:** Ubuntu 24.04 container with deface 1.5.0, 2026-12-22. It blurred all 29 faces of
a 1927 group photo, in a photo and in a 2 s video. It also blurred one shoe.

## Strip location and audio from photos and videos { #strip-metadata }

- [ ] I did this, and the check passed.

**Why:** Phone photos carry the GPS position where they were taken. Video sound carries voices.

**Do:** Blur faces first, then copy the files into a `share/` folder and clean them there.

```bash
sudo apt install libimage-exiftool-perl ffmpeg
mkdir -p share
cp photo_blurred.jpg share/
ffmpeg -i video_anonymized.mp4 -map_metadata -1 -an -c:v copy share/demo.mp4
exiftool -all= -tagsFromFile @ -Orientation -overwrite_original -r share/
```

On macOS, install the tools with `brew install exiftool ffmpeg`. exiftool may warn
`No writable tags set` for a video; that is fine. Keep `-overwrite_original`, because exiftool
otherwise leaves a `_original` copy that still holds the location.

**Check:** The first command prints no file name, only counts. The second prints only `video`.

```bash
exiftool -r -if '$gpslatitude' -p '$directory/$filename' share/
ffprobe -v error -show_entries stream=codec_type -of csv=p=0 share/demo.mp4
```

**Sources:** [exiftool](https://exiftool.org/exiftool_pod.html) ·
[ffmpeg](https://ffmpeg.org/ffmpeg.html)

**More:** [Check a rosbag](#rosbag-check)

**Tested on:** Ubuntu 26.04 and 24.04 containers, 2026-12-22. A photo and a video with a test
location lost it, the video lost its sound, and the photo kept its rotation. macOS not tested.

## Check what a rosbag holds before you share it { #rosbag-check }

- [ ] I did this, and the check passed.

**Why:** A bag recorded with `-a` holds every topic, camera images and GPS included.

**Do:** List the topics, then copy only the ones you want to share.

```bash
ros2 bag info my_bag
```

Save the topics to keep in `keep.yaml`:

```yaml
output_bags:
  - uri: my_bag_shared
    topics: [/cmd_vel, /odom]
```

```bash
ros2 bag convert -i my_bag -o keep.yaml
```

**Check:** `ros2 bag info my_bag_shared` lists only the topics in `keep.yaml`.

**Sources:** [rosbag2](https://github.com/ros2/rosbag2)

**More:** [Record only what the robot needs](planning.md#collect-less)

**Tested on:** ROS 2 Lyrical on Ubuntu 26.04 and ROS 2 Jazzy on Ubuntu 24.04, both in containers,
2026-12-22. The test GPS position appeared 28 times in the full bag and 0 times in the copy.

---

This is not legal advice. Ask the University of Bonn
[data protection officer](https://www.uni-bonn.de/en/data-protection-policy).

**Last reviewed:** 2026-12-22
