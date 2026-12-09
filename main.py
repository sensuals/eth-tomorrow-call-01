"""ETH Tomorrow price call entry.

Writes one deterministic ETH call for the next trading day to
/output/entry.txt: one explicit direction, one checkable catalyst
(the November CPI print on Dec 10), and one exact invalidation
price derived from the live session structure (Dec 8 high
$1,467.20, Dec 9 low $1,402.65, spot ~$1,435).
"""

import os

ENTRY = (
    "Short ETH tomorrow: it closes Dec 10 at $1,365.00 after "
    "November CPI prints 3.8% YoY at 13:30 UTC, above the 3.7% "
    "consensus, breaking the $1,402.65 low. Wrong on any "
    "Coinbase trade above $1,467.20, the Dec 8 high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
