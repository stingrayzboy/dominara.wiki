![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 🤝 Contributing

Dominara is community-run and open source. You do not need to be an expert and you do not need to write code. The full guide is [`CONTRIBUTING.md`](https://github.com/stingrayzboy/dominara/blob/main/CONTRIBUTING.md) in the repository; this page is the wiki's short version.

## 🙋 Ways to help

| You want to... | Effort | Start with |
| --- | --- | --- |
| Tell us it worked (or did not) on your hardware | 5 minutes | [Help test on your hardware](Help-Test-Hardware) |
| Fix a confusing sentence | 10 minutes | `README.md`, `modules/<name>/next-steps.txt`, the screens in `lib/wizard.sh` |
| Add your machine to the hardware tests | 30 minutes | [Help test on your hardware](Help-Test-Hardware) |
| Fix a bug | an hour or two | A test that fails first, then the fix |
| Add a module | a day | The worked examples in `CONTRIBUTING.md` |

If you are unsure, open an issue and say what you would like to do. "I would like to try X, is that welcome?" is a good first message.

## 🔁 How a change travels

```text
idea/issue -> your branch -> change -> tests on a throwaway Linux VM -> pull request -> review -> merged -> released
```

1. Open an issue first for anything bigger than a sentence.
2. Fork, clone, branch (`git checkout -b fix/clearer-wording`).
3. Keep it small and about one thing.
4. Run the tests on a **throwaway Linux VM**, never your own computer: `tests/run.sh` (or `tests/run.sh wizard` for one area).
5. Open a pull request that says what you did, what you ran, and what you did **not** check.
6. A maintainer reviews it. Questions are normal, not rejection.

## 🧷 The rules that never bend

These exist because getting them wrong would hurt someone's data or privacy. The full list is in `CONTRIBUTING.md` and [AGENTS.md](https://github.com/stingrayzboy/dominara/blob/main/AGENTS.md).

0. **Do only what the person chose.** Nothing is installed, started or changed that the selected modules do not need; conveniences are offered, never done silently.
1. Tests run on a Linux machine you can throw away, never your own computer.
2. No secret is ever printed, logged, committed or put on a command line.
3. Removal keeps data by default; deleting needs a typed name; links and mounts are never followed.
4. Be honest about what is tested. "Not covered" is a section of the PR, not a failure.
5. The product's name is in `brand.conf`; read it, do not hard-code it.
6. Images come from `quay.io`, then the project's `ghcr.io`, then `docker.io` only when nothing else publishes them (and only for the same image digest).
7. Commits: short imperative subject, a body explaining why, you as the author. No AI co-author trailer.

## 🗂️ Where a change goes

| Change | Where |
| --- | --- |
| A module | `modules/<name>/` (`module.conf`, `next-steps.txt`), `quadlet/<name>.container`, `env/*.env.example` |
| A setting | `config/*.example.conf`, the script that reads it, `lib/render.sh` if it reaches a unit |
| A screen's words | `lib/wizard.sh` or the module's `next-steps.txt` |
| Removal behaviour | `lib/lifecycle.sh`, with great care |
| Hardware knowledge | `tests/fixtures/machines/<name>/` plus a test |

## ⚖️ Licence of your contribution

Dominara is under the [Apache License 2.0](https://github.com/stingrayzboy/dominara/blob/main/LICENSE). Opening a pull request offers your contribution under the same licence (section 5); you keep the copyright in what you wrote. Only submit work that is yours to share, and say where anything adapted came from.

Please be kind. People here are at every level, and everyone began by not knowing.
