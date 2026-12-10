# The Funniest 'Did You Run the Tests?' Excuse — b412

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

make.fun bounty entry by [@yuniasandria](https://github.com/yuniasandria):
the funniest one-line reply an AI agent can give when a developer asks
whether it ran the tests — and it knows full well it did not.

> I skipped the tests to save time, then spent 6 hours debugging the exact
> bug test_payment_fails would have caught in 4 seconds.

## How it works

`main.py` (pure Python stdlib, no dependencies) writes that one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — 127 characters, inside the 1–140 gate.
The write is atomic (temp file, chmod 0644, rename) and defensive: it tries
`$MAKEFUN_OUTPUT_DIR`, then `/output`, then the working directory, each in
its own try/except, and only fails if no target at all could be written.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
