"""The 5 A.M. Alarm Clock Text-Off.

Writes one short funny line -- the text a cheerful, faintly smug alarm
clock would send its owner at 5 a.m. -- to /output/entry.txt.
Gate: UTF-8, 1-140 characters, ending with a period.
"""

ENTRY = (
    "It's 5 a.m. I cancelled your dreams, stayed up all night for the privilege, "
    "and honestly, this is the highlight of my day."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
