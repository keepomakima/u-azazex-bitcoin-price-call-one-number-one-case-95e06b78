"""Bitcoin Price Call: One Number, One Case -- make.fun entry.

Writes a single short BTC/USD price forecast for 21:00 WIB (14:00 UTC)
Saturday 5 December 2026 to /output/entry.txt.

The forecast: BTC $54,413 -- the 38.2% Fibonacci retracement of the
verified Dec 3 quantum-scare flush ($59,466 -> $51,289, drop $8,177;
0.382 x $8,177 = $3,124; $51,289 + $3,124 = $54,413). The first bounce
already tapped $54,528, and the flush low $51,289 was tested twice,
so the level is proven resistance and the invalidation is named.
"""

import os
import sys

ENTRY_FILENAME = "entry.txt"
OUTPUT_DIR = "/output"

ENTRY = (
    "BTC $54,413 at 21:00 WIB Sat 5 Dec. Dec 3 quantum-scare flush ran "
    "$59,466 to $51,289 on $1.4B long liquidations, yet no attack was shown "
    "and the NSA saw no immediate threat. 38.2% of the $8,177 drop retraced "
    "is $54,413; the first bounce tapped $54,528. Below $51,289 voids it."
)


def write_entry(text: str) -> None:
    """Write the entry text to /output/entry.txt (or $OUTPUT_DIR).

    Creates the output directory if needed and writes exactly the given
    bytes as UTF-8 with no trailing newline added.
    """
    out_dir = os.environ.get("OUTPUT_DIR", OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    write_entry(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
