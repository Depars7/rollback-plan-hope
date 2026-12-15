"""One funny line about deploying code on a Friday, under 140 characters.

Fixed text: no input, no randomness, no network. Each run writes the
same bytes to entry.txt in MAKEFUN_OUTPUT_DIR, or /output by default.
"""

import os

# Hope has left for the weekend; so has the rollback plan.
LINE = "Friday deploy done. The rollback plan is hope, and hope left for the weekend."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
