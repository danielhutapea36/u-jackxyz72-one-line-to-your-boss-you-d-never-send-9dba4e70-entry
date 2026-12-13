#!/usr/bin/env python3
"""One line to your boss you'd never send.

Competition: u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70
Prints exactly one line (and nothing else) on stdout.

Usage:
    python3 main.py            # print the line
    python3 main.py --self-test   # run the self-test checks
"""

import subprocess
import sys

LINE = "You thanked the whole team for my weekend, then took Monday off to recover from yours."

BANNED = ["fuck", "shit", "bitch", "damn", "hell", "crap", "asshole", "bastard"]

# The exact moment from the brief: the boss publicly thanks the whole
# team for MY weekend of work, then takes Monday off to recover from
# HIS weekend. One true detail, no profanity, no insult beyond the
# joke itself.
#
# RE-DRAFT 13 Dec 2026 ~12:45 WIB: the previous line ("You asked for my
# honest opinion, then scheduled a meeting to explain why my opinion
# was wrong.") was retired after the parent's fresh field re-check
# (3,630 submissions) found a 4-word collision ("scheduled a meeting
# to") in live submission 01a26d61-0e4f-721c-baa0-192c96c9c237. This
# line is 0 five-word / 0 four-word collisions against the same fresh
# field (3,630 titles + 3,586 previews + 7 own/retired lines).


def _check(name, ok, failures):
    print(("PASS" if ok else "FAIL") + f"  {name}")
    if not ok:
        failures.append(name)
    return ok


def self_test() -> int:
    failures = []
    # 1. Non-empty.
    _check("line is non-empty", len(LINE) > 0, failures)
    # 2. At most 200 characters (competition limit).
    _check("line is at most 200 chars", len(LINE) <= 200, failures)
    # 3. Exactly one line: no newline inside.
    _check("line is a single line", "\n" not in LINE and "\r" not in LINE, failures)
    # 4. No leading whitespace.
    _check("no leading whitespace", LINE == LINE.lstrip(), failures)
    # 5. No trailing whitespace.
    _check("no trailing whitespace", LINE == LINE.rstrip(), failures)
    # 6. No double spaces.
    _check("no double spaces", "  " not in LINE, failures)
    # 7. No control characters.
    _check("no control characters", all(ord(c) >= 32 for c in LINE), failures)
    # 8. UTF-8 round-trip: encode, decode, identical.
    _check("UTF-8 round-trip identical",
           LINE.encode("utf-8").decode("utf-8") == LINE, failures)
    # 9. No banned content (profanity / slurs).
    lowered = LINE.lower()
    _check("no banned content", not any(w in lowered for w in BANNED), failures)
    # 10. Ends with a full stop: one complete sentence.
    _check("ends with a full stop", LINE.endswith("."), failures)
    # 11. Names the exact moment from the brief.
    _check("names the exact moment (thanked team for my weekend, Monday off)",
           "thanked" in LINE and "weekend" in LINE and "Monday" in LINE, failures)
    # 12. Word count in a one-liner range (<= 30 words).
    _check("word count <= 30", len(LINE.split()) <= 30, failures)
    # 13. stdout is exactly the line plus one newline, byte-exact.
    out = subprocess.run([sys.executable, __file__],
                         capture_output=True, check=True).stdout
    _check("stdout is exactly line + newline",
           out == (LINE + "\n").encode("utf-8"), failures)
    # 14. Determinism: 4 separate runs produce byte-identical output.
    runs = [subprocess.run([sys.executable, __file__],
                           capture_output=True, check=True).stdout
            for _ in range(4)]
    _check("deterministic across 4 runs",
           all(r == runs[0] for r in runs), failures)
    print(f"self-test: {14 - len(failures)}/14 passed")
    return 0 if not failures else 1


def main() -> int:
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        raise SystemExit(self_test())
    raise SystemExit(main())
