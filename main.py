# SPDX-License-Identifier: MIT
"""Write one status line: the quick fix that became a three-day rewrite."""

import os
from pathlib import Path

STATUS_LINE = (
    "Great news: the 5-minute null check is merged! \U0001f389 "
    "It took 3 days and 9 service migrations, and the null is still "
    "there \u2014 but now it has monitoring, alerts, and its own dashboard."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
