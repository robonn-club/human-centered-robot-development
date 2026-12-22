# Something is wrong

Stop, disconnect, then revoke.
{ .subtitle }

Protect people first, then cut off access.
Keep the evidence, and recover from a computer you trust.

## Stop, disconnect, and revoke from another device { #stop-disconnect-revoke }

- [ ] I did this, and the check passed.

**Why:** The longer access stays open, the more an attacker can change.

**Do:**

1. Stop the robot with its physical switch.
2. Disconnect it: switch off Wi-Fi or pull the network cable. Do not wipe it yet.
3. From a computer you trust, change your passwords and end unknown sessions.
4. Delete exposed GitHub tokens and SSH keys. Remove unknown keys from `~/.ssh/authorized_keys` on your other robots.
5. Write down the time and what you saw. Tell your team or lab lead.
6. Keep the old disk or SD card if anyone needs to investigate, and flash a fresh image.
7. Change the Wi-Fi password the robot knew. Redo the [flashing](flashing.md) and
   [Wi-Fi](shared-wifi.md) cards before it rejoins a network.

In Germany, [cybersicherheit.nrw](https://www.cybersicherheit.nrw/cybersicherheitsvorfall-bei-privatpersonen)
lists help for private people.

**Check:** You see no unknown session or key, the old token no longer works, and the robot
runs a fresh image.

**Sources:** [BSI account takeover checklist](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/Broschueren/Wegweiser_Checklisten_Flyer/Checkliste_BSI_ProPK_Fremdzugriff_Account.html)

**More:** [Respond safely](../guides/robot-topics.md#respond)

**Not tested:** No incident was exercised.

---

**Last reviewed:** 2026-12-21
