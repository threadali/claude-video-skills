# Worked example, the editing and analytics scripts

Four more scripts ship with the skills. Each block below is the command and what it printed on the sample file in the repo, unedited. All four need Python 3 and nothing else.

## Cuts in a rough recording

```
python skills/video-edit-cut-list/scripts/find_cuts.py skills/video-edit-cut-list/assets/sample-rough-cut.srt --keep
```

```
| # | Cut from | Cut to | Saves | Kind | Sure or check | Words |
|---|---|---|---|---|---|---|
| 1 | 0:00.4 | 0:01.6 | 1.2 s | filler | sure | Um, okay so |
| 2 | 0:01.8 | 0:03.8 | 2.0 s | silence | sure | no speech |
| 3 | 0:03.9 | 0:07.1 | 3.2 s | restart | sure | Today I want to show you how to |
| 4 | 0:13.6 | 0:15.7 | 2.1 s | silence | sure | no speech |
| 5 | 0:15.8 | 0:19.1 | listen | filler | check | 2 inside. First, um, pull the wheel out and, you know, put i |
| 6 | 0:22.8 | 0:27.9 | listen | slow | check | And then the pads. |
| 7 | 0:31.8 | 0:33.2 | 1.4 s | silence | sure | no speech |
| 8 | 0:33.4 | 0:34.3 | 0.9 s | filler | sure | Uh |

Captions read 11. Recording runs 0:39.6 from first word to last.
Sure cuts 6, saving 11.2 s. Left after sure cuts 0:28.4.
To check by ear 2.

Keep ranges after the sure cuts
1. 0:07.1 to 0:13.6
2. 0:15.7 to 0:31.8
3. 0:34.3 to 0:40.0
```

The full cut list built from this, with the editorial cuts and a cover for every jump, is in [the cut list example](../../skills/video-edit-cut-list/references/cut-list-example.md).

## Ten YouTube titles

```
python skills/youtube-title-thumbnail/scripts/check_titles.py skills/youtube-title-thumbnail/assets/sample-titles.txt --search "squeaky disc brake"
```

```
| # | Title | Length | First 40 characters | Result |
|---|---|---|---|---|
| 1 | How to stop a squeaky disc brake in 5 minutes | 45 | How to stop a squeaky disc brake in 5 mi | ok. Note search words in the first 40 |
| 2 | Why do my bike brakes squeal when it rains? | 43 | Why do my bike brakes squeal when it rai | ok. Note search words missing squeaky disc brake |
| 3 | The brake cleaning mistake that makes the squeal worse | 54 | The brake cleaning mistake that makes th | ok. Note search words missing squeaky disc |
| 4 | 3 causes of disc brake squeal and the fix for each | 50 | 3 causes of disc brake squeal and the fi | ok. Note has and, check it is one idea, search words missing squeaky |
| 5 | Rubbing alcohol or brake cleaner, which stops the squeal? | 57 | Rubbing alcohol or brake cleaner, which  | ok. Note search words missing squeaky disc |
| 6 | Squeaky disc brake? Clean the rotor, not the pads | 49 | Squeaky disc brake? Clean the rotor, not | ok. Note search words in the first 40 |
| 7 | Stop brake squeal with a rag and sandpaper | 42 | Stop brake squeal with a rag and sandpap | ok. Note has and, check it is one idea, search words missing squeaky disc |
| 8 | Everything you need to know about why your bicycle disc brakes are squeaking | 76 | Everything you need to know about why yo | FAIL 16 over 60. Note search words missing squeaky brake |
| 9 | STOP Your Brakes SQUEALING FOREVER!! | 36 | STOP Your Brakes SQUEALING FOREVER!! | FAIL 3 words in capitals, row of symbols. Note search words missing squeaky disc brake |
| 10 | Disc brake squeal fixed at home, no new pads | 44 | Disc brake squeal fixed at home, no new  | ok. Note search words missing squeaky |

Titles read 10. FAIL, 2 to fix
```

## A retention curve against the channel's usual

```
python skills/video-retention-review/scripts/read_retention.py skills/video-retention-review/assets/sample-retention.csv --usual 65,45,30
```

```
| Checkpoint | Time | This video | Channel usual | Gap |
|---|---|---|---|---|
| 30 seconds | 0:30 | 48% | 65% | -17 |
| Midpoint | 4:00 | 39% | 45% | -6 |
| End | 8:00 | 23% | 30% | -7 |

| From | To | Change | What it is |
|---|---|---|---|
| 4:00 | 4:10 | -6.0 points | cliff |
| 5:20 | 5:30 | +2.5 points | spike, viewers replayed or skipped to here |
| 5:30 | 5:40 | -2.5 points | back down after the spike |

Lost in the first 30 seconds 52 points. Lost at cliffs 6 points. Lost to the slow slide 19 points.
Furthest behind the channel's usual at 30 seconds, by 17 points.
The gap does not grow after 30 seconds, so the loss is in the opening.
```

The review written from this is in [the retention review example](../../skills/video-retention-review/references/review-example.md).

## A channel's own numbers

```
python skills/youtube-channel-audit/scripts/channel_numbers.py skills/youtube-channel-audit/assets/sample-videos.csv
```

```
Videos read 12.
Median views 665. Median impressions 32,500. Median click rate 1.5%. Median share watched 21%.

| Video | Views | Views against median | Click rate against median | Share watched against median | Mark |
|---|---|---|---|---|---|
| Fix a flat tyre without taking the wheel off | 21,900 | 32.9x | 4.3x | 2.3x | winner |
| How to stop a squeaky disc brake in 5 minutes | 18,400 | 27.7x | 4.1x | 2.2x | winner |
| Why your chain keeps skipping and the 2 minute f | 9,200 | 13.8x | 3.7x | 2.1x | winner |
| How to index your gears in 4 steps | 7,600 | 11.4x | 3.5x | 2.0x | winner |
| New stock in the shop this month | 830 | 1.2x | 1.1x | 0.9x |  |
| We went to the trade show | 720 | 1.1x | 1.1x | 0.9x |  |
| Shop vlog week 31 | 610 | 0.9x | 0.9x | 1.0x |  |
| Shop vlog week 33 | 540 | 0.8x | 0.9x | 1.0x |  |
| Shop vlog week 43 | 520 | 0.8x | 0.9x | 1.0x |  |
| Shop vlog week 41 | 500 | 0.8x | 0.9x | 1.0x |  |
| Shop vlog week 38 | 480 | 0.7x | 0.8x | 1.0x |  |
| Meet the team | 450 | 0.7x | 0.8x | 0.8x |  |

Uploads 12 over 98 days, about 0.9 a week.
Gap between uploads, median 7 days, longest 33 days, shortest 2 days.
The longest gap is three times the usual or more, so the rhythm is uneven.
```

The audit written from this is in [the channel audit example](../../skills/youtube-channel-audit/references/audit-example.md).
