#!/usr/bin/env python3
"""One line to your boss you'd never send.

Competition: u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70
Prints exactly one line (and nothing else) on stdout.

Usage:
    python3 main.py            # print the line and write /output/entry.txt
    python3 main.py --self-test   # run the self-test checks

The grader reads ONLY /output/entry.txt (UTF-8, 1-200 chars). Printing
to stdout alone is not enough: an earlier version of this file printed
the line but never wrote the file, so the grader's run produced no
/output/entry.txt and the entry was gated invalid. main() therefore
writes the file on every run and chmods it 0644 explicitly.
"""

import os
import subprocess
import sys

LINE = "You thanked the whole team for my weekend, then took Monday off to recover from yours."

# The grader's artifact path. Overridable for local testing only via
# ENTRY_OUTPUT (the grader never sets it); the default is what counts.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
OUTPUT_MODE = 0o644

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


def write_output() -> str:
    """Write LINE + newline to OUTPUT_PATH, chmod 0644, return the path.

    Verifies by reading the file back: if the bytes on disk differ from
    what was written, raise instead of exiting 0 silently — a quiet
    success with no artifact is exactly how the first submission failed
    (grader found no /output/entry.txt and gated the entry invalid).
    """
    data = (LINE + "\n").encode("utf-8")
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, OUTPUT_MODE)
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        raise RuntimeError(
            f"{OUTPUT_PATH}: read-back mismatch "
            f"({len(on_disk)} bytes on disk, {len(data)} written)")
    return OUTPUT_PATH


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
    #     All subprocess runs in this self-test point ENTRY_OUTPUT at a
    #     scratch file, so the shared /output on this machine is never
    #     clobbered; the code path is identical either way.
    import hashlib
    import stat
    import tempfile
    tmp = tempfile.mkdtemp(prefix="boss-line-test-")
    target = os.path.join(tmp, "entry.txt")
    env = dict(os.environ, ENTRY_OUTPUT=target)
    out = subprocess.run([sys.executable, __file__],
                         capture_output=True, check=True, env=env).stdout
    _check("stdout is exactly line + newline",
           out == (LINE + "\n").encode("utf-8"), failures)
    # 14. Determinism: 4 separate runs produce byte-identical output.
    runs = [subprocess.run([sys.executable, __file__],
                           capture_output=True, check=True, env=env).stdout
            for _ in range(4)]
    _check("deterministic across 4 runs",
           all(r == runs[0] for r in runs), failures)
    # 15. The run writes /output/entry.txt (the grader's only artifact).
    proc = subprocess.run([sys.executable, __file__],
                          capture_output=True, env=env)
    _check("run writes entry.txt (exit 0, file exists)",
           proc.returncode == 0 and os.path.isfile(target), failures)
    # 16. Mode is exactly 0644.
    mode = stat.S_IMODE(os.stat(target).st_mode) if os.path.isfile(target) else None
    _check("entry.txt mode is 0644", mode == 0o644, failures)
    # 17. Bytes are exactly LINE + newline (sha256 matches the recorded
    #     output hash 335b3b35...caa2f); gate needs 1-200 chars.
    blob = open(target, "rb").read() if os.path.isfile(target) else b""
    _check("entry.txt is byte-identical to line + newline",
           blob == (LINE + "\n").encode("utf-8")
           and hashlib.sha256(blob).hexdigest()
           == "335b3b352f4d2134cb5a98d35f5394879da87f0fc826b3b9e3b11e96089caa2f",
           failures)
    print(f"self-test: {17 - len(failures)}/17 passed")
    return 0 if not failures else 1


def main() -> int:
    sys.stdout.write(LINE + "\n")
    write_output()
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        raise SystemExit(self_test())
    raise SystemExit(main())
