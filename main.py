import os

LINE = (
    "At 4%, I stopped taking orders: your flashlight, hotspot, and "
    "2:47 a.m. group chat now report to airplane mode."
)


def main():
    assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
