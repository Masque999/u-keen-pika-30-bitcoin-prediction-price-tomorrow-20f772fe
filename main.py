"""Bitcoin price forecast for the close of 6 December 2026.

Writes one short forecast (1-280 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR. The forecast is a fixed, hand-chosen call:
$55,400 at the close of 6 December 2026, the day after entries close.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December at $55,400. "
    "The 3 December washout to $50,819 flushed $2.64B of liquidations "
    "and left RSI near 18, yet the low held and the bounce reclaimed "
    "$53,000. Holding $50,800, price pushes through $54,200 toward "
    "$55,400. A close below $50,800 voids this call."
)


def main() -> None:
    # The gate requires UTF-8 text of 1 to 280 characters, not only
    # whitespace, with no leading or trailing whitespace. The text is
    # a single paragraph: no newline inside, so the judge reads it whole.
    assert "\n" not in ENTRY, "entry must be a single line of text"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "$55,400" in ENTRY, "entry must name the predicted price"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back what was written: a silent partial write must fail loudly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
