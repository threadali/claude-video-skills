# Caption example

The sample file that ships with this skill, repaired. It belongs to a made up bike shop's 20 second vertical video for Reels and Shorts. The words were checked against the approved script. No audio was on hand, so the split times inside captions 3 to 5 have to be checked by ear.

## Before
The checker found 7 problems in 7 captions with a limit of 32 characters a line.

| Caption | Problem | What was done |
|---|---|---|
| 3 | 72 characters in one line, 60 characters a second | Split into three captions over the time of the old 3 and 4 |
| 4 | Overlap of 0.10 s, and it says "Wipe the rotor" a second time | Removed. The script has the line once |
| 5 | On screen for 0.40 s | Joined with the next one |
| 6 | Three lines | Joined with 5 and broken at the phrase |
| 8 | Numbered 8 where 7 was expected | File numbered again from 1. The script shows no line is missing |

## After

```
1
00:00:00,000 --> 00:00:01,900
This brake screamed
a minute ago.

2
00:00:02,000 --> 00:00:04,900
If your disc brake squeals,
check for dirty pads.

3
00:00:05,000 --> 00:00:06,700
Pull the wheel,

4
00:00:06,800 --> 00:00:08,900
then wipe the rotor
with rubbing alcohol

5
00:00:09,000 --> 00:00:10,900
on a clean rag.

6
00:00:11,000 --> 00:00:14,900
Sand the pads lightly
until the shine is gone.

7
00:00:15,000 --> 00:00:17,900
Refit the wheel, then
bed the pads in.
```

The checker prints PASS. The fastest caption runs at 18.6 characters a second.

## Report to the owner
- **Corrected.** One line that appeared twice was removed. No name or number changed.
- **Check by ear.** Where "then wipe" starts, set at `0:06.8`, and where "on a clean rag" starts, set at `0:09.0`.
- **Not verified.** Nothing in the file is a name. "Rotor" and "rubbing alcohol" match the script.

## Burned in style for this video

| Choice | Value |
|---|---|
| Words at once | Two lines of 3 to 5 words |
| Position | Just below the middle, above the bottom 670 pixels, since the video also goes to Reels |
| Contrast | White on a dark box, since the workshop wall is bright |
| Highlight | "dirty", "rubbing alcohol", "shine", in the brand orange |
| Font | The shop's bold sans. A suggestion until the shop confirms it |
| Movement | None |

In the shot of the rag on the rotor the caption would cover the hand, so the caption block sits higher for that whole shot.
