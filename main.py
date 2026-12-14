#!/usr/bin/env python3
"""Round 5 entry: the battery presents Exhibit A."""

import os

LINE = (
    "Exhibit A: 6% at 11:48 p.m., you opened the camera anyway. "
    "The flash has entered a guilty plea; sentencing is one charger."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
