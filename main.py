"""Write the Friday deploy line to entry.txt.

The text is fixed: no input, no randomness, no network.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = 'Friday deploy done. The rollback plan is hope, and hope left for the weekend.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
