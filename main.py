"""Entry for 'Missed the 9 AM Call? Best One-Line Excuse Wins'.

The excuse is built to be sent as-is: a small, specific morning mishap
that a real person could plausibly live through, with no alarm-clock,
traffic, or oversleeping cliche. Being locked out in socks, with the
phone still inside, explains the absence completely in one line.
"""

import os

# One line, under the 120-character gate; the phone gets the last laugh.
EXCUSE = (
    "Sorry, I locked myself out taking the trash out in socks; "
    "my phone stayed inside and presumably joined without me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
