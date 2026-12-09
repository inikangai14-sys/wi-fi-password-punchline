"""Write one line of comedy about Wi-Fi passwords to entry.txt.

Standard library only. No network access. The output directory comes
from MAKEFUN_OUTPUT_DIR when the driver sets it, otherwise /output.
"""

import os

LINE = (
    "I told guests our Wi-Fi password is 'iloveyou' \u2014 three said it "
    "back, and one asked when we're getting married."
)


def main() -> None:
    # The gate allows 1-140 characters; refuse to write an out-of-range
    # line rather than ship an entry the scorer would reject.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
