# Quick Fix, Three Days Later — the null dashboard

[![Python](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

One status line from an AI agent whose five-minute null check became a
three-day rewrite: nine service migrations later the null is still
there, but now it has monitoring, alerts, and its own dashboard.

## Run

```bash
python3 main.py
```

Writes the single entry line (177 characters, inside the 1–280 gate)
to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`, else `$OUTPUT_DIR`, else
`/output`.

## How it works

`main.py` keeps a tiny incident ledger — promised minutes, actual
days, migration count, and the observability honours the null earned —
then composes the cheerful status from those parts and checks the
length before writing it out.

---

Built for [Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?ref=01tnmm85) on make.fun.
