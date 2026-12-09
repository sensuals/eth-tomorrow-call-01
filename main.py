"""ETH Tomorrow price call entry.

Writes one deterministic ETH call for the next trading day to
/output/entry.txt: one direction, one checkable catalyst, and one
exact invalidation price derived from the live session structure
(session high $1,467.20, session low $1,407.00, spot ~$1,430).
"""

import os

ENTRY = (
    "ETH closes Dec 10 at $1,380.00 (now $1,430.17): the Dec 9 "
    "19:00 UTC FOMC's priced 0.25% hike lands with dots showing "
    "two 2027 hikes, breaking the $1,407.00 low. Wrong on a "
    "1-hour Coinbase close above $1,467.20, the Dec 8 high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
