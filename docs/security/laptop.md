# Setting up your laptop

Protect what can change your robot.
{ .subtitle }

Whoever controls your accounts and laptop can change what your robot runs.
Do these three cards once, and they protect every robot you build.

## Add a passkey or 2FA to email and GitHub { #account-2fa }

- [ ] I did this, and the check passed.

**Why:** Your email can reset other passwords, and GitHub holds the code your robot runs.

**Do:**

1. Open your email provider's security settings. Add a passkey or an authenticator app.
2. On GitHub, open **Settings → Password and authentication** and turn on two-factor authentication.
3. Store the recovery codes somewhere other than this laptop.

**Check:** Sign out and sign in again. The site asks for the passkey or a second code.

**Sources:** [GitHub two-factor setup](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication) ·
[GitHub passkeys](https://docs.github.com/en/authentication/authenticating-with-a-passkey/about-passkeys)

**More:** [Your other accounts and devices](../more.md)

**Not tested:** Settings differ between providers.

## Give your SSH key a passphrase { #ssh-passphrase }

- [ ] I did this, and the check passed.

**Why:** Anyone who copies an unprotected key file can sign in to your robot and push as you.

**Do:** Add a passphrase to your key. If your key has another file name, use that one.

```bash
ssh-keygen -p -f ~/.ssh/id_ed25519
```

No key yet? Run `ssh-keygen -t ed25519` and enter a passphrase when asked.

**Check:** This command now fails with `incorrect passphrase`. If it prints your public key,
the key is still unprotected.

```bash
ssh-keygen -y -P "" -f ~/.ssh/id_ed25519
```

**Sources:** [ssh-keygen manual](https://man.openbsd.org/ssh-keygen)

**More:** [Apps and tools](../guides/secure-apps-and-tools.md)

**Tested on:** Ubuntu 26.04 container, 2026-12-21.

## Lock and encrypt the laptop { #disk-encryption }

- [ ] I did this, and the check passed.

**Why:** A lost, unencrypted laptop gives away your keys, tokens and signed-in browser sessions.

**Do:**

- **Ubuntu:** Choose disk encryption when you install. An existing install usually needs reinstalling.
- **macOS:** Turn on FileVault, and keep the recovery key away from the Mac.

Then set the screen to lock when you walk away.

**Check:** On a Mac, `fdesetup status` prints `FileVault is On.` On Ubuntu, the entry mounted
at `/` is, or sits under, an entry of type `crypt`.

```bash
lsblk -o NAME,TYPE,MOUNTPOINTS
```

**Sources:** [Apple FileVault](https://support.apple.com/en-euro/guide/mac-help/mh11785/27/mac/27) ·
[Ubuntu security suggestions](https://ubuntu.com/server/docs/explanation/security/security_suggestions/)

**More:** [Ubuntu Desktop](../guides/linux-ubuntu-desktop.md) ·
[Your other devices](../more.md)

**Not tested:** No encrypted disk or Mac was checked.

---

**Last reviewed:** 2026-12-21
