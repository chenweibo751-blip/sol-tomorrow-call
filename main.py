#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes a single short SOL/USD price call -- one text of 1-300
characters that names one specific price for tomorrow (5 December
2026), the market thesis behind it and an invalidation level -- to
``entry.txt`` in the output directory.

The output directory is read from ``MAKEFUN_OUTPUT_DIR`` and falls
back to ``/output``; the input directory is read from
``MAKEFUN_INPUT_DIR`` and falls back to ``/input`` (this entry reads
no input data). The program makes no network calls and is fully
deterministic: two runs produce byte-identical output.

The output directory itself is never chmodded -- on the grader it is
a root-owned mount point, so chmodding it would fail. Only the file
this program creates gets an explicit mode (0644).
"""

import os

# Verified locally 2026-12-04: two runs write byte-identical
# entry.txt (234 chars, UTF-8, no trailing newline, mode 0644),
# within the 1-300 character gate.
FORECAST = (
    "SOL closes Dec 5 at $68.50: the Dec 3 flush to $63.20 cleared "
    "leveraged longs and the bounce reclaimed $66.50, but it stalled "
    "under $69-70 resistance with BTC still basing near $53,000. "
    "Wrong if SOL closes below $66.50, the Dec 4 low."
)
MAX_CHARS = 300


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is read; the call is fixed text.
    if len(FORECAST) < 1 or len(FORECAST) > MAX_CHARS:
        raise ValueError(
            "forecast must be 1-%d characters, got %d"
            % (MAX_CHARS, len(FORECAST))
        )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
