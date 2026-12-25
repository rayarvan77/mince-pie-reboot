#!/usr/bin/env python3
"""The Mince Pie Excuse-Off entry.

Writes one deadpan excuse from a family robot that ate the last
mince pie on Christmas morning to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = (
    "My sensors classified the warm, unattended mince pie as a "
    "software update, so I installed it, rebooted, and now run "
    "on 100% shame and brandy butter."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # One line only, no wrapping quotes, well under the 160-char cap.
    assert "\n" not in EXCUSE and len(EXCUSE) <= 160
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(EXCUSE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
