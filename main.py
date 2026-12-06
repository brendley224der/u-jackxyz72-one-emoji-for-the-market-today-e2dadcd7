#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the single glyph that best
captures the crypto market on Saturday 6 December 2026.

THE MARKET TODAY (checked before picking, 6 Dec 2026 ~11:20 WIB):
  * Bitcoin crashed to ~$41,666 on Friday 5 Dec, its lowest since Feb 2024,
    and briefly touched $40,811 — 65.5% below its all-time-high close of
    $124,720 (6 Oct 2025). Dec 3-4 was the 4th-worst two-day fall since 2015.
  * ~$3.9 billion in crypto liquidations in 24h; ~530,000 traders wiped out.
  * Trigger: a quantum-cryptography scare — on 2 Dec the NSA / White House
    warned frontier AI may threaten current encryption.
  * Yet Bitcoin clawed back from ~$40.8k to ~$43k and keeps trading into the
    Fed meeting on 8-9 Dec. The market is not flatlining quietly; it is
    staggering on after being killed. (Saturday low $40,833 on Binance;
    recovered to $43,289 by 21:08 UTC.)

FIRST PICK (revised away): U+1FAA6 headstone — "here lies the market".
  It says the market died, which is true, but it misses the second half of
  today: the market did not stay dead. It bounced, it twitches, it keeps
  shambling into next week. A headstone is a finished story; today is not.

REVISED PICK (final): U+1F9DF ZOMBIE.
  The market today is undead: killed 65% from its high, half a million
  traders liquidated, $3.9B vaporised — and still walking. A zombie is the
  dead thing that refuses to lie down, which is exactly a market that
  crashes to a near-three-year low and then claws back $2,000 in an evening
  while everyone waits for the Fed. It is funnier than a chart arrow, sharper
  than a skull (the skull is only death; the zombie is death plus the
  shambling bounce), and it could only be today's pick: no other day this
  year combined a 65%-from-ATH corpse with a live bounce.

Output is exactly one emoji, no words, no trailing newline — nothing else.
Pure standard library only; no network access is used or needed.
"""

import os

EMOJI = "\U0001F9DF"  # ZOMBIE — the market today: dead, but still walking.


def main() -> None:
    # Guard the gate: the entry must be exactly one emoji, nothing else.
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji, got %r" % EMOJI)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
