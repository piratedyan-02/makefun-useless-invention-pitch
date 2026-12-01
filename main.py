#!/usr/bin/env python3
"""Write one useless-invention pitch to /output/entry.txt.

Entry for the make.fun bounty "The Useless Invention Pitch Tank"
($2, https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line, at most 200
characters, selling a completely useless everyday invention — a made-up
object with a name, an ordinary job it manages to do worse than
nothing, and a straight face throughout. The joke is funny on the
first read and clever underneath: a toaster that needs Wi-Fi to toast,
so breakfast arrives cold, late, and asking for a firmware update.
"""

import os
from pathlib import Path

LINE = (
    "Meet the Bluetooth Toaster: it toasts your bread over Wi-Fi, so "
    "breakfast arrives cold, late, and needing a firmware update."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
