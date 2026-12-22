# Adding packages or AI models

Know whose code you run.
{ .subtitle }

Every package, script and model file you add can act with your robot's permissions.
Check where it comes from before you run it.

## Check the publisher and file type before you run it { #check-before-running }

- [ ] I did this, and the check passed.

**Why:** Installing a package, or loading some model files, can run someone else's code.

**Do:**

1. Open the project's official page. Compare the publisher and the exact package name.
2. Prefer `.safetensors` model files to `.bin`, `.pt`, `.pth`, `.pkl` or `.ckpt` files.
3. Never set `trust_remote_code=True` unless you have read that code.
4. Read a script before you run it. Never pipe a download straight into a shell.
5. Give AI agents no keys and no motor control without your approval.

A container started with `--privileged` or `--network host` is not a safe sandbox. It can reach
your robot's devices or network.

List the files in your project that may run code when loaded:

```bash
find . -type f \( -name '*.bin' -o -name '*.pt' -o -name '*.pth' -o -name '*.pkl' -o -name '*.ckpt' -o -name '*.joblib' \)
```

**Check:** For each file in the list, you can name the publisher and the version. A `.bin` file
can also be harmless, such as firmware.

**Sources:** [Hugging Face pickle scanning](https://huggingface.co/docs/hub/security-pickle) ·
[safetensors](https://huggingface.co/docs/safetensors/index) ·
[Custom model code](https://huggingface.co/docs/transformers/custom_models) ·
[Docker run options](https://docs.docker.com/engine/containers/run/)

**More:** [AI components](../guides/robot-topics.md#ai)

**Tested on:** The file search ran in an Ubuntu 26.04 container, 2026-12-21. No model was loaded.

---

**Last reviewed:** 2026-12-21
