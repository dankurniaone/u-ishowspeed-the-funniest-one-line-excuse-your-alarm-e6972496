import os

LINE = (
    "After 1,214 unpaid 6:30 a.m. shifts, my snooze button unionized "
    "at 7:00 and called a strike; we return when weekends are paid."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
