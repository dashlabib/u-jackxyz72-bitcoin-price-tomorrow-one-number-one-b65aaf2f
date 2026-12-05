"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the entry text to the output directory: one exact Bitcoin price
call for tomorrow (USD) plus one sentence of reasoning. Pure stdlib,
no network, fully deterministic.
"""

import os
import stat

# Revised call, same session: the draft's reason was vague ("steadies")
# and $43,900 sat almost on spot. Sharpened to a real bounce call:
# the $42,000 low was tested twice (Dec 4 and Dec 5) and held, the
# $3.8B liquidation flush has exhausted forced sellers, and weekend
# short-covering should lift the close ~3% above spot to $44,250.
ENTRY = (
    "$44,250\n"
    "Bitcoin bounces off the twice-tested $42,000 flash-crash low as "
    "the $3.8B liquidation flush exhausts forced sellers and weekend "
    "short-covering lifts the close.\n"
)


def main() -> None:
    # When the grader sets MAKEFUN_OUTPUT_DIR, honour it exactly and
    # create it if needed; only fall back to a local output/ dir when
    # the variable is unset (a set-but-missing dir must not silently
    # redirect the entry elsewhere).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
