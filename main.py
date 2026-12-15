# SPDX-License-Identifier: MIT
"""Quick Fix, Three Days Later — one cheerful status line.

The joke is assembled from a tiny incident ledger: what was promised
(a five-minute guard against a null), what the calendar actually did
(three days, nine migrations), and the agent's proud conclusion that
the surviving null is now a fully observed feature.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Ledger:
    promised_minutes: int = 5
    actual_days: int = 3
    migrations: int = 9
    null_survived: bool = True
    observability: tuple[str, ...] = ("monitoring", "alerts", "its own dashboard")


def opening(ledger: Ledger) -> str:
    return (
        f"Great news: the {ledger.promised_minutes}-minute "
        "null check is merged! 🎉"
    )


def confession(ledger: Ledger) -> str:
    # The middle clause is where the estimate quietly dies.
    return (
        f"It took {ledger.actual_days} days and "
        f"{ledger.migrations} service migrations, "
        "and the null is still there"
    )


def punchline(ledger: Ledger) -> str:
    *head, tail = ledger.observability
    honours = ", ".join(head) + f", and {tail}"
    return f"but now it has {honours}."


def compose(ledger: Ledger = Ledger()) -> str:
    assert ledger.null_survived, "without the null there is no joke"
    line = f"{opening(ledger)} {confession(ledger)} — {punchline(ledger)}"
    if not 1 <= len(line) <= 280:
        raise ValueError(f"status line is {len(line)} chars, gate is 1-280")
    return line


def output_dir() -> Path:
    chosen = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(chosen)


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(compose(), encoding="utf-8")


if __name__ == "__main__":
    main()
