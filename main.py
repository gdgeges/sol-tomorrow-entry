#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a one-sentence SOL/USD price call for tomorrow (2026-12-10) to
/output/entry.txt, per the competition kit (program/v1).

The call is a fixed, deterministic text: the grading sandbox has no
network, so the program ships the call itself. The call was written on
2026-12-09 from verified market data of that evening (see LESSONS.md
for the data and the candidate comparison).

Standard library only. No network, no randomness, no time dependence:
two runs produce byte-identical output.

The price levels are named constants so the call can be re-targeted
without touching the sentence shape; the sentence itself is assembled
from them and validated against the kit gate below.
"""

import os
import sys

# Call levels for 2026-12-10 (SOL $62.82, +6.36% in 24h, 2026-12-09 23:57 CST).
TARGET_PRICE = 57        # where SOL falls to on Dec 10
INVALIDATION_PRICE = 65  # a close above this kills the call
CALL_DAY = "Dec 10"

CALL = (
    "SOL falls to $%d on %s as Warsh's 25bp hike unwinds the 6%% "
    "bounce, high-beta SOL leading the selloff; a close above $%d kills "
    "the call."
    % (TARGET_PRICE, CALL_DAY, INVALIDATION_PRICE)
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Gate validation: kit range 1-160 chars, single line, no padding."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        "entry is %d characters, outside the %d-%d gate"
        % (len(text), MIN_CHARS, MAX_CHARS)
    )
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip() and text == text.strip(), (
        "entry must not be blank or padded"
    )
    assert "  " not in text, "entry must not contain padding (double spaces)"
    assert text.isascii(), "entry must be plain ASCII"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence ending with a period"
    )


def main(argv) -> int:
    validate(CALL)
    if len(argv) > 1:
        output_path = argv[1]
    else:
        output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    # Write-back verification: re-read the file and assert equality.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == CALL, "write-back mismatch: file content differs from CALL"
    validate(written)
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
