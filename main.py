#!/usr/bin/env python3
"""Release Notes From Real Life (u-mgwals-release-notes-from-real-life-d5b2f040).

Writes one brutally honest changelog line to /output/entry.txt.
Single line, 105 characters, deterministic: the same bytes on every run
(verified 2x, sha256 d3dfe7fd147d090b977081be3e7e59556115e7c366a87801235c1642086a6763).

Winning line (K1 #1 of 12 candidates, 4 structures dueled — see CANDIDATES.md):
alarm snooze, the one everyday bug no top-30 entry on either sibling
patch-notes board used. Version prefix + fixed + second-clause escalation
+ concrete numbers, punch on the last words.
"""

import os

LINE = (
    "v6.0.3: fixed the alarm snoozing itself 7 times; "
    "the user still blames the phone. Known issue since 2019."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
