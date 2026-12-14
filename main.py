import os

LINE = (
    "Captain Battery speaking: at 9% we're diverting to the nearest "
    "charger, and your 47 open tabs have just been deplaned."
)


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line outside 1-200 character gate")
    if len(LINE.split()) > 25 or "\n" in LINE or "  " in LINE:
        raise ValueError("line outside word/format gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
