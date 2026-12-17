"""Cold-email subject line formula entry for make.fun.

Writes one reusable fill-in subject-line formula plus one filled
example to entry.txt inside the output directory the harness
provides through MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = (
    "[Name] — [peer] cut [pain] by [X%] in [time]; "
    "same at [company]? → Maya — Loopwork cut "
    "demo no-shows by 38% in 30 days; same at Northwind?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
