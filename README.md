# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/tenma325/lock-the-character-lock-the-look/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/tenma325/lock-the-character-lock-the-look/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty [Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976) ($2 prize pool).

**Entry:** A reusable character-locked AI video formula (960 characters)
built around original character Nia, a twelve-year-old mapmaker — a
reference sheet with identity anchors (nia_ref.png), a verbatim shot
template with seed 441207, continuity rules (reference 0.80,
LoRA/adapter 0.65, match cut on the compass glint), one constant voice
profile with 40ms lip-sync tolerance, and QC/export defaults
(1080x1920, 24fps, H.264, -16 LUFS) with a troubleshooting checklist.

## About this entry

This entry was written around a simple conviction: consistency is
not something you fix in post, it is something you decide up front.
Nia stays recognisable because her anchors are named before any
scene is described — the coily bob, the amber eyes, the teal coat,
the cream scarf and the brass compass on her left wrist never move.
Only the bracketed action, place and camera are allowed to change,
which means a second creator can stage a completely different
story and still cast exactly the same girl in every single shot.
The voice follows the same rule, with one profile for all dialogue.
If a shot drifts, the formula re-rolls it with the same seed
instead of rewriting the prompt and drifting everything else too.

## Run

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

Running the script first checks that every lock is present in the
formula text, then writes the entry itself to `/output/entry.txt`
and prints it together with its character count for a quick review.

MIT licensed.

Note: re-skinning this formula for a new character means replacing the anchors, never loosening the locks.
