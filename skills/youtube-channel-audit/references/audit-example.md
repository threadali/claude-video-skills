# Channel audit example

A made up bike shop's YouTube channel. The owner exported twelve long videos from the last three months with views, impressions, click rate and share watched, and wants repair bookings from the channel. Retention graphs were not sent. The export is the sample file that ships with this skill.

## What the script printed
```
python scripts/channel_numbers.py assets/sample-videos.csv
```

```
Videos read 12.
Median views 665. Median impressions 32,500. Median click rate 1.5%. Median share watched 21%.
```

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

```
Uploads 12 over 98 days, about 0.9 a week.
Gap between uploads, median 7 days, longest 33 days, shortest 2 days.
The longest gap is three times the usual or more, so the rhythm is uneven.
```

## 1. The one fix
Stop the weekly shop vlog and make a repair how to in its place. The four how to videos each sit at 11 times the median views or more, with three to four times the click rate and twice the share watched. All eight other videos sit at or under 1.2 times the median. The viewer comes for fixes and the channel spends two uploads in three on something else. For the next three videos, pick three repairs asked about at the repair desk and title each as the how to videos are titled.

## 2. Three things that work
| What | Shown by |
|---|---|
| A title that names the fault and the time the fix takes | "How to stop a squeaky disc brake in 5 minutes" |
| A promise of an easier way than the viewer expects | "Fix a flat tyre without taking the wheel off" |
| Staying on one repair for the whole video | All four winners, each watched about twice as far as the median |

## 3. What not to do yet
Do not redesign the thumbnails or change the upload day. If the topic fix and a new look arrive together, nobody can tell which one worked.

## 4. The seven checks
| # | Check | Result | Note |
|---|---|---|---|
| 1 | Promise | problem | Titles split between repairs and shop news, so a stranger cannot say what the channel is for |
| 2 | Topics | problem | The fix above |
| 3 | Package | pass on the how to videos | Vlog titles are all one shape, "Shop vlog week" and a number |
| 4 | Openings | not checked | Videos were not watched for this example |
| 5 | Retention | not checked | Graphs not sent. Share watched alone favours the how to videos |
| 6 | Rhythm | problem | A 33 day gap in October against a usual 7 days |
| 7 | Next step | not checked | Descriptions and end screens not sent |

## 5. How to tell it worked
Views and click rate on the next three uploads against the median of 665 views and 1.5 percent. Look two weeks after the third upload.

## 6. Not checked
Openings, retention graphs, descriptions, end screens and where the views come from. Send the three newest retention graphs and one description to finish checks 4, 5 and 7.

Nothing was changed on the channel. The median here is pulled down by the vlogs, so it will rise as they stop, and the comparison should then use the new median.
