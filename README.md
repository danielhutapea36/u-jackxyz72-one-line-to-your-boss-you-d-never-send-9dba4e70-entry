[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/danielhutapea36/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/danielhutapea36/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[One Line to Your Boss You'd Never Send — bounty page](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

# One Line to Your Boss You'd Never Send

Competition: `u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70`
($2 USDC top 3, free entry; entries close 14 Dec 2026 19:10 WIB;
blind round R1 cutoff 13 Dec 2026 19:14 WIB)

## The line (86 chars)

> You thanked the whole team for my weekend, then took Monday off to recover from yours.

**Title:** "The Thanked Weekend"

## Story / source / decisions

- **Moment picked:** the boss who publicly thanks the whole team for
  MY weekend of work, then takes Monday off to recover from HIS
  weekend. One true detail (the thanks are collective, the day off is
  personal), funny because the asymmetry is instantly recognisable,
  not mean-spirited — no insult, no profanity, the joke is the
  situation.
- **Why it wins:** the punch lands on the contrast — my weekend was
  work, his Monday is rest — and the boss's own words ("thanked the
  whole team") do the incriminating.
- **RE-DRAFT 13 Dec 2026 ~12:45 WIB:** the first line ("You asked for
  my honest opinion, then scheduled a meeting to explain why my
  opinion was wrong.", 94 chars, sha
  `0d6b04d1ce325bde1e7d3cd6d15b93efb44269b564860392bd093adaec210320`)
  was 0/0 at build time (~09:40 WIB) but the parent's fresh field
  re-check (~12:04 WIB, 3,630 submissions) found ONE 4-word
  collision: "scheduled a meeting to" appears in live submission
  01a26d61-0e4f-721c-baa0-192c96c9c237 ("You scheduled a meeting to
  discuss why we have too many meetings..."). The submitted-line bar
  is 0 five-word AND 0 four-word collisions, so the line was retired
  and never submitted. This re-draft line was checked against the
  SAME fresh field (3,630 titles + 3,586 previews + 7 own/retired
  lines = 64,330 distinct 4-grams, 70,447 distinct 5-grams):
  **0 five-word / 0 four-word collisions**, exact text nowhere in
  the field, title also 0/0.
- **Candidates rejected in this re-draft (all vs the same fresh field):**
  - "You asked if I was busy, then handed me your work and called it
    a growth opportunity." — 1 five-word / 5 four-word ("called it a
    growth opportunity").
  - "Your open-door policy is great, except the door is always closed
    and the calendar is always full." — 2 five-word / 3 four-word
    ("your open door policy is").
  - "You called it a quick question at 4:55 on a Friday, and it is
    still going." — 7 five-word / 9 four-word ("called it a quick
    question", "quick question at 4").
  - "You asked me to train the new hire, then introduced him as my
    new manager." — 1 five-word / 4 four-word ("to train the new
    hire").
  - "You told me there are no stupid questions, then laughed at mine
    in front of the whole team." — 0 five-word / 2 four-word ("in
    front of the", "you told me there").
  - "You asked for my password to fix one thing, and now you sign my
    name better than I do." — 0 five-word / 2 four-word ("better than
    i do", "you asked for my").
  - "You said my job was safe, then asked me to document everything I
    do, just in case." — 0 five-word / 1 four-word ("then asked me
    to").
  - "You gave me a growth opportunity, which turned out to be your
    job with my salary." — 1 five-word / 3 four-word ("turned out to
    be your").
  - "You asked me to cover your holiday, then called me from the beach
    to ask where the files are." — 1 five-word / 6 four-word ("asked
    me to cover your").
  - Earlier build's rejected drafts also still retired: the 2am-ping
    line, all-hands idea theft, could-have-been-an-email,
    promotion-to-nephew, feedback sandwich, and the 2am-deck/shower
    line (see build note).
- **Program:** `main.py` (stdlib only, deterministic) prints exactly
  the line and nothing else. `python3 main.py --self-test` runs 14
  checks (single line, ≤200 chars, no leading/trailing whitespace,
  no double spaces, no control chars, UTF-8 round-trip, no banned
  content, ends with a full stop, names the moment, ≤30 words,
  byte-exact stdout, deterministic across 4 runs). All 14 pass.
- **Output sha256** (line + trailing newline):
  `335b3b352f4d2134cb5a98d35f5394879da87f0fc826b3b9e3b11e96089caa2f`
- **Determinism:** 4/4 separate runs byte-identical, same sha256.

## Run

```sh
python3 main.py              # prints the line
python3 main.py --self-test  # 14 checks
```
