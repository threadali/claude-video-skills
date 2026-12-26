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

# Second example, a Short read from a screenshot

The same made up channel posted a 24 second Short, "Why your chain skips". The owner sent a screenshot of the curve, the script and the usual numbers for its last eight Shorts. All values were read by eye and are rounded to the nearest five.

**The answer in one line.** People chose to watch and then left at second 9, right after the answer was given, so hold back how to check the chain until after the cause.

| Number | This Short | Usual for the last eight |
|---|---|---|
| Viewed and not swiped away | 75% | 70% |
| Average share watched | 55% | 75% |

| Time | What happened | Line or picture at that time | Likely reason | Confidence |
|---|---|---|---|---|
| 0:00 to 0:02 | Holds | "Your chain skips under load." Close shot of a chain jumping a tooth | The first frame shows the fault itself | likely |
| 0:09 to 0:12 | Falls by about 30 points | "It is worn. That is all it is." | The question of the title is settled and nothing new is opened | possible |
| 0:12 to 0:22 | Steady slide | The speaker explains what chains are made of, one still shot | Extra to the title, one picture for ten seconds | possible |

- **Main shape.** A cliff. The viewed share is above the usual, so the first frame and the first line stay as they are.
- **One change for the next Short.** Follow the answer in the same breath with the next question, such as "Here is how to tell in ten seconds", and show that check. The number to watch is the average share watched, now 55 percent.
- **Keep.** Opening on the fault in close up.
- **Do not change yet.** The length. With the middle fixed, 24 seconds may be right.
- **For the live Short.** Pin a comment that says how to check a chain for wear, and link the long video that shows it.
- **Not checked.** Replays, which cannot be told from a screenshot this size, and traffic sources, which were not sent.
