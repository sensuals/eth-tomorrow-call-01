"""ETH Tomorrow price call entry.

Writes one deterministic ETH call for the next trading day to
/output/entry.txt: one direction, one checkable catalyst, and one
exact invalidation price derived from the live session structure
(session high $1,467.20, session low $1,407.00, spot ~$1,430).
"""

import os

ENTRY = (
    "ETH falls tomorrow through $1,407.00 to $1,380.00 as the "
    "Dec 9 19:00 UTC FOMC lifts its target range to 4.00-4.25%. "
    "Wrong on any trade above $1,467.20."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
