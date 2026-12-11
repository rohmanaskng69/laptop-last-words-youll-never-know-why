#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — entry.

The line, in the dying laptop's own voice (resigned, petty, deadpan):

    At 1%, I ran your code once more. It works now. You'll never know why.

How it works. Beat one spends the laptop's final charge on one last
run of the owner's code. Beat two is the miracle every programmer
knows: it works now, for no reason anyone can name. Beat three turns
the death itself into the punchline — the explanation is not lost by
accident, it is withheld on purpose, and the grave is the one place
the owner cannot debug. That is the third thought: not "delete my
history", not "tell my charger I loved her", not the 47 tabs — the
laptop dies as the sole witness to why the code finally worked.

Anchors: 1% battery, your code, one more run. Voice: a machine that
has screamed through its fan for years choosing spite over a goodbye.
Punch word last: "why". Seventy characters, inside the 1-120 gate.

Skills actually used: oneliner-craft (cliche ban, third thought,
specificity pass, punch word last), loss-autopsy (premise originality,
two-plus beats, flat absurd claim with no hedging, second emotion —
the laugh curdles into debugging dread), local_judge rubric v2
(blind both-order duels against real past winners, plus an
independent second judge from a different model family).

Output contract (kit gate): /output/entry.txt, UTF-8, 1-120 chars.
Deterministic, standard library only, no network, no randomness.
The file is written with mode 0644 so the sealed grader, reading as
another user, can open it (this VM's umask makes a plain open()
create 0660 — loss-autopsy Pola 10). Exactly the line, no newline.
"""

import hashlib
import os
from pathlib import Path

LINE = (
    "At 1%, I ran your code once more. "
    "It works now. You'll never know why."
)

EXPECTED_MD5 = "5255870d5080ef64e1f08b6ee3811115"


def entry_path() -> Path:
    """Output location: $OUTPUT_DIR/entry.txt, default /output/entry.txt."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate allows 1-120"
    assert hashlib.md5(data).hexdigest() == EXPECTED_MD5, "line changed!"
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
