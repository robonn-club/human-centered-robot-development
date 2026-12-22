# Human-centered robot development

Protect yourself, your robot and the people around it, with short security, privacy and ethics
checks for each moment of a build. A project of [Robonn](https://robonn.de).

Each card gives one action, a way to check it, and where it was tested.

**Read it:** <https://robonn-club.github.io/human-centered-robot-development/>

## Security protects you and your robot (7 moments, 14 cards)

| Moment | What you protect |
|---|---|
| [Setting up my laptop](docs/security/laptop.md) | Your accounts, SSH key and disk |
| [Flashing the robot](docs/security/flashing.md) | The robot's logins |
| [Joining shared Wi-Fi](docs/security/shared-wifi.md) | The robot's topics and ports |
| [Pushing my code](docs/security/pushing-code.md) | Secrets in your repository |
| [Adding packages or AI models](docs/security/packages-and-models.md) | What runs on the robot |
| [Demoing near people](docs/security/demo.md) | Visitors near a moving robot |
| [Something is wrong](docs/security/something-wrong.md) | People first, then access |

## Privacy protects the people your robot records (4 moments, 9 cards)

| Moment | What you protect |
|---|---|
| [Planning what the robot records](docs/privacy/planning.md) | Data you never need to collect |
| [Recording people](docs/privacy/recording.md) | Visitors, neighbours and drone flights |
| [Storing and sharing data](docs/privacy/storing-and-sharing.md) | Faces, locations and rosbag topics |
| [Data got out](docs/privacy/data-leak.md) | The people in a leaked file |

## Ethics answers to the people your robot affects (5 moments, 11 cards)

| Moment | What you protect |
|---|---|
| [Running a study with people](docs/ethics/studies.md) | Participants: ethics vote, consent, codes |
| [Who your robot affects](docs/ethics/affected-people.md) | People beyond the user; the AI Act |
| [Agriculture](docs/ethics/agriculture.md) | The farmer's data and wildlife |
| [Energy](docs/ethics/energy.md) | Household routines and live grids |
| [Logistics](docs/ethics/logistics.md) | Workers near the robot |

Each moment is one page, and each card on it is one action with one check.

Four guides hold the longer reading: [Go deeper on your robot](docs/guides/robot-topics.md),
[From account to robot](docs/guides/security-from-account-to-robot.md),
[Apps and tools](docs/guides/secure-apps-and-tools.md) and
[Ubuntu Desktop](docs/guides/linux-ubuntu-desktop.md). The [SROS 2 lab](docs/labs/ros2-sros2-lab.md)
uses demo nodes without actuators. [More](docs/more.md) links official advice for phones, routers
and scams.

This project is education. A ticked card does not certify that a robot is secure, safe or
lawful. Privacy and ethics cards name EU and German law, but they are not legal advice.

## Run the site locally

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdocs serve
```

Open `http://127.0.0.1:8000` in your browser. Ticks stay in the browser; the site collects no
data.

## Check your change

```bash
python tools/check_local_links.py
python tools/check_guide_metadata.py
mkdocs build --strict
```

## Contribute tested improvements

Start with the [contribution guide](CONTRIBUTING.md) and the
[project plan](docs/research/project-plan.md). The
[reader test](docs/research/workshop-validation.md) shows whether builders can use the cards.

Use the [software license](LICENSE) for code and the [content license](LICENSE-CONTENT.md) for
original prose and artwork. See the [Code of Conduct](CODE_OF_CONDUCT.md),
[maintainers](MAINTAINERS.md), and [security policy](SECURITY.md).
