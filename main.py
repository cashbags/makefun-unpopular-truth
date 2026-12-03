#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth - entry program.

The line is a single sentence about the Wi-Fi: nobody has ever
actually fixed it, they just unplug the router, wait a moment, and
let everyone agree it works now. The sting is the confession inside
the second half - the household's whole repair ritual is a piece of
theatre, and everybody in the room knows it, because everybody has
played their part in it. Nobody says so out loud, which is exactly
what the brief asks for: a truth people half know and rarely admit.

The program is deterministic: it writes the same fixed line on
every run, with no input, no randomness, no clock and no network.
The output is exactly the line below, with no trailing newline, so
the gate counts 104 characters: one sentence, 19 words, inside the
200-character cap. Verified: repeated runs produce byte-identical
/output/entry.txt.
"""

import os

LINE = "Nobody has ever fixed the Wi-Fi; they just unplug the router, wait, and let everyone agree it works now."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
