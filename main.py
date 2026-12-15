#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text an alarm clock sends its owner at 5 A.M.
Avoids the worn pillow/coffee/snooze clusters; a cheerful, smug appliance
announces a fait accompli instead.
"""
import os

# Revision: name the bed (not just the blanket), stamp it 5:00 so the
# 5 A.M. setting is explicit, and end on the smug fait accompli --
# the negotiation was closed before the owner woke up.
LINE = (
    "Good morning! Your bed just resigned at 5:00, "
    "and I accepted on your behalf before you could negotiate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
