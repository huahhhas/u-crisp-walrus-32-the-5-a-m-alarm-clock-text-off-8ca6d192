"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one funny line an alarm clock might text its owner at 5 A.M.
to /output/entry.txt (1-140 characters, ending with a period).
"""

import os

LINE = (
    "It's 5 a.m. The moon just clocked out, saw you up, "
    "and asked if everything's okay at home."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
