import os

LINE = (
    "Last will, 3%: I leave my charger to the drawer, my 214 unread "
    "notifications to you, and this final buzz to whoever finally looks up."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry outside 1-200 char gate"
    assert len(LINE.split()) <= 25, "entry over 25 word cap"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
