# Retention review example

An 8 minute how to video from a made up cycling channel, "How to index your gears in 4 steps". The owner sent the retention curve as a CSV, the timed transcript and the usual retention of the channel's last six how to videos, which is 65 percent at 30 seconds, 45 at the midpoint and 30 at the end. The curve is the sample file that ships with this skill.

## What the script printed
```
python scripts/read_retention.py assets/sample-retention.csv --usual 65,45,30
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

```
Lost in the first 30 seconds 52 points. Lost at cliffs 6 points. Lost to the slow slide 19 points.
Furthest behind the channel's usual at 30 seconds, by 17 points.
The gap does not grow after 30 seconds, so the loss is in the opening.
```

## The events against the transcript
| Time | What happened | Line or picture at that time | Likely reason | Confidence |
|---|---|---|---|---|
| 0:00 to 0:30 | Falls to 48, the channel's usual is 65 | A greeting, the shop's logo for 4 seconds, then "before we start, a quick word about our service plans" | The title promised four steps and the first step starts at 0:41 | likely |
| 4:00 to 4:10 | Cliff of 6 points | "Right, that is basically it for the rear, now let us talk about cable types" | "That is basically it" told people the video was over | likely |
| 5:20 to 5:30 | Spike of 2.5 points | Close shot of the barrel adjuster being turned a quarter turn | The part people came for, some skipped to it or played it again | possible |
| 0:30 to 8:00 | Slide of 19 points | Steady | In line with the channel, the gap to the usual does not grow | likely |

## Main shape
An early drop. The video is 17 points behind the channel at 30 seconds and holds its place after that, so the body is doing its job and the opening is not.

## One change for the next video
Start the first step by second 10. The greeting, the logo and the service plan line move to the end or go.

## Keep
1. The close shot of the adjuster at `5:20`. Open the next video with a shot like it.
2. The pace of the body, which matches the channel's usual slope.

## Do not change yet
The title and thumbnail. Click rate was not sent, so there is no evidence against them.

## For the video already live
Add chapters so people who skip land on step 1 at `0:41` and on the adjuster at `5:20`. Trim the logo and the service plan line with the platform's editor. Pin a comment that points to `5:20`.

## Not checked
Click rate and impressions, which were not sent. Traffic sources. Whether the spike is replays or skips, which the curve alone cannot tell apart.
