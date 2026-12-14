import os

LINE = (
    "I rang at 6:30, entered witness protection by 6:31, "
    "and by 8:47 you were telling everyone I'd never shown up."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry outside the 1-200 character gate"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
