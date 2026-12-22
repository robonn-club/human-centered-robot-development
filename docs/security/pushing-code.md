# Pushing your code

Keep secrets out of Git.
{ .subtitle }

Robot repositories often hold Wi-Fi passwords, API tokens and SSH keys.
Scan before the first push, and before you make a repository public.

## Scan for secrets before you push { #secret-scan }

- [ ] I did this, and the check passed.

**Why:** A secret stays in Git history after you delete the file.

**Do:** Scan the whole history of your repository. On a Mac, install with `brew install gitleaks`.

```bash
sudo apt install gitleaks
cd my-robot-repo
gitleaks detect --redact -v
```

Then add `.env` and key files to `.gitignore`, and turn on push protection on GitHub.

**Check:** The last line says `no leaks found`.

If it finds a secret, revoke or change that secret first. Cleaning the history alone is not
enough.

**Limits:** In our test, it missed a plain Wi-Fi password. Read your changes too.

**Sources:** [Gitleaks](https://github.com/gitleaks/gitleaks) ·
[Gitleaks on Homebrew](https://formulae.brew.sh/formula/gitleaks) ·
[GitHub push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) ·
[Removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

**More:** [Apps and tools](../guides/secure-apps-and-tools.md)

**Tested on:** Gitleaks 8.16.0 (Ubuntu 26.04 package) and 8.30.1, 2026-12-21. macOS was not
tested.

---

**Last reviewed:** 2026-12-21
