import os

LINE = (
    "3% and negotiating: plug me in now and I'll forget the 47 "
    "screenshots of your ex you took at 1:12 a.m."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in LINE and "  " not in LINE, "single line, no double spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
