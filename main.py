"""Alarm-clock excuse entry for make.fun.

Writes one line, in the clock's own voice, to /output/entry.txt.
The gate wants UTF-8 text of 1 to 200 characters that is not only
whitespace. This checks the line against that before writing, then
reads the file back and compares it byte for byte.

Standard library only. No network.
"""

import os
import sys

# A set time, nine minutes of ringing, then the turn: the sleeper
# absorbed the sound into a dream, and the clock treats that as a
# shift it has already worked.
LINE = (
    "I rang at 7:00 for nine minutes, but you turned me into a tiny "
    "ambulance in your dream, so I drove my whole shift in there and "
    "clocked out."
)

OUTPUT = "/output/entry.txt"


def check(text):
    if not text.strip():
        return "empty or whitespace only"
    if len(text) > 200:
        return "over 200 characters"
    if "\n" in text or "\r" in text:
        return "more than one line"
    text.encode("utf-8")
    return None


def main():
    problem = check(LINE)
    if problem:
        print("gate check failed: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUTPUT, "wb") as handle:
        handle.write(data)
    with open(OUTPUT, "rb") as handle:
        written = handle.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(LINE), OUTPUT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
