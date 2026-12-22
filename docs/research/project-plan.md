# Lead with checklists builders can finish, and keep the guides behind them

The site gives a robot builder one action and one check at each moment of a build. Longer
guides explain the reasons. The release holds 16 moment pages with 34 cards: 14 on security, 9
on privacy and 11 on ethics.

## The first reader is a student or hobby builder

This builder runs ROS 2 on a Raspberry Pi or Jetson, works from a laptop, pushes to GitHub and
joins shared Wi-Fi. Cards use those words and leave out organizational terms.

For phones, routers and scams, **More** links official guides instead of copying them. Teams
that ship robots to customers are a later audience.

## A card earns its place by being checkable

Each card names a moment, an action, a reason, a check, its sources and its test status. A card
that has no check belongs in a guide instead.

Add a card only when a reader test or a builder asks for one. A short section that gets done
helps more than a long one that gets skimmed.

## Privacy and ethics cards name the law, but give no legal advice

These cards cite EU and German law by article and link the official text. Each page sends
readers to the University of Bonn data protection officer for advice.

Recheck legal dates at every review, because the AI Act's dates moved in 2026. Ethics cards are
practices, so their checks ask for written evidence instead of a command.

## Tests decide what the cards may claim

Run a command before the card prints it, and record the platform. Show that a protection blocks
something, and that the same probe succeeds without it.

Recheck release-specific commands and sources when ROS 2 or Ubuntu changes. Keep labs isolated
and without actuators.

## The next step is a reader test, then distribution

1. Run the [reader test](workshop-validation.md) with five builders, across all three sections.
2. Fix the cards they stall on, and print the measured time on each card.
3. Link the checklist from Prototype Space, the guidebook and Discord.
4. Make a one-page lab poster with a QR code for demo days.

Do not build accounts, analytics, security scores or a scanner.

## The 2026-12-22 cut keeps only pages a builder needs

The reflection dashboard went, because nothing linked to it and its worksheet scored readers.
Six personal-security guides gave way to links, and five robot guides merged into one.

Four guides and the SROS 2 lab remain. Each added page needs an owner and a review date, so add
one only when a reader test asks for it.

## Publishing and upkeep stay small

MkDocs builds the site, and GitHub Pages serves it. It loads nothing from third parties and
keeps ticks in the reader's browser.

Code is MIT and original prose is CC BY 4.0. One named person should own card reviews;
[maintainers](../../MAINTAINERS.md) lists only the team so far.

## The release works when builders finish cards

- Four of five test readers finish one card within 10 minutes without help.
- Each of them can say what the card protects against.
- Every card names a source and states whether it was tested.
- The strict site build and both repository checks pass.

**Last reviewed:** 2026-12-22
