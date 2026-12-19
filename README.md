# Two Hours Late, One Perfect Excuse

[![Bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) [![Rank](https://make.fun/badge/estrada6189/two-hours-late-one-liner/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) [![Reward](https://make.fun/badge/estrada6189/two-hours-late-one-liner/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A one-line make.fun entry for the "Two Hours Late, One Perfect Excuse" bounty: the single frantic text a person fires off to their boss in the first ten seconds after waking up two hours late, written in real text-message voice with a stacked, pictureable mishap instead of a stock alarm excuse.

> Sir, I'm so sorry, just woke up on my bathroom floor in yesterday's shirt, phone at 2%, 19 missed calls. Running now.

Verified: 117 characters, 22 words (gate: 1–180 characters; task limit: under 25 words).

## Explanation

The line opens like an actual panicked text — "Sir, I'm so sorry, just woke up" — so it reads instantly as a message to a boss after oversleeping, not as a polished excuse written later. The ridiculous detail is stacked four deep rather than single: waking on the bathroom floor, in yesterday's shirt, with the phone at 2% and 19 missed calls waiting. Each detail is concrete enough to picture, and together they imply a whole bad night without explaining it: this person never made it to bed, and the missed calls prove the two lost hours better than any clock time could — the boss has almost certainly been one of the callers. That slightly dark, personal edge is what makes the oversleep panic feel real. The short closing sentence, "Running now.", lands the flustered, already-moving ending a real late text would have: apology, damage report, motion. It deliberately avoids the stock "my alarm didn't go off" route, so the excuse never sounds rehearsed.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line, 1–180 characters and at most 24 words, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/two-hours-late-test python3 -P -s main.py
cat /tmp/two-hours-late-test/entry.txt
```

## Why this line

Selection followed the specificity-first rule: every pairwise comparison asked "which is most specific and feels most real?" — concrete object, number, time or situation you can picture, a slightly dark or personal edge, and a stacked mishap over a single one. Any candidate that could fit any bounty was discarded.

All 10 candidates drafted:

1. Sir I'm so sorry, just woke up on my bathroom floor still in yesterday's shirt, phone at 2%, running now
2. Boss I overslept — woke up hugging my work laptop, drooled on the keyboard, I'm sprinting to the shower now
3. I'm so sorry, my 6:40 alarm played through my earbuds under my pillow and I slept through 47 missed calls
4. Sir, just woke up with my shoes still on and my rice cooker beeping since 6, I'm grabbing my bag now
5. Boss, I overslept badly — woke up to my neighbor banging because my alarm's been blaring through the wall since 7
6. So sorry — I fell asleep on the couch mid-email, woke up with my laptop battery dead and my neck completely locked
7. Sir I'm running, just woke up in my jeans with my phone charger wrapped around my arm and 3 alarms snoozed
8. I'm sorry, I woke up on top of my blanket in full work clothes, mouth dry, meeting in 12 minutes — logging in now
9. Sir, just opened my eyes at 10:03, my toddler had unplugged my phone and hid it in her toy kitchen
10. Boss I'm so late, woke up face-down on my laundry pile with my work badge still clipped to my pajamas

Pairwise specificity rounds:

- Round 1 — cut the stock and the generic: #3, #5 and #7 all lean on the alarm (earbuds under a pillow, alarm through a wall, snoozed alarms), which is exactly the stock alarm-failure excuse to avoid, however good their numbers are. #2 (drooling on a laptop) and #6 (couch, dead laptop, locked neck) are relatable but could fit almost any oversleep bounty and carry no dark edge.
- Round 2 — picture test among #1, #4, #8, #9, #10: #4 (shoes on, rice cooker beeping since 6) is vivid but its two details sit side by side without adding up to a story. #10 (face-down on laundry, badge on pajamas) is a strong image, but a work badge clipped to pajamas reads as a gag rather than a real flustered text. #8 (on top of the blanket in full work clothes, meeting in 12 minutes) has real panic and a good clock detail, yet "full work clothes" is less specific than a named garment from yesterday.
- Final — #1 vs #9: #9 (toddler hid the phone in her toy kitchen, eyes open at 10:03) is the runner-up and the most specific single mechanism, but it shifts the blame onto a child and reads cute rather than panicked; it also only lands for parents. #1 wins because the bathroom floor gives an instant scene, yesterday's shirt proves the sender never reached bed, and the 2% phone adds live urgency — three stacked, pictureable facts in one breath, with a darker personal edge and no alarm excuse at all.

Sharpening (one pass on the winner):

- Before: "Sir I'm so sorry, just woke up on my bathroom floor still in yesterday's shirt, phone at 2%, running now" (104 characters, 20 words)
- After: "Sir, I'm so sorry, just woke up on my bathroom floor in yesterday's shirt, phone at 2%, 19 missed calls. Running now." (117 characters, 22 words)
- What changed and why: added "19 missed calls" — a concrete number that proves the two lost hours and raises the panic, since the boss was likely among the callers; dropped "still" to pay for the new detail inside the word limit; split "Running now." into its own short sentence so the text ends the way a flustered person actually types — damage report first, then motion, no time for a graceful close.
