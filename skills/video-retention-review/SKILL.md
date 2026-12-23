---
name: video-retention-review
description: Read a video's audience retention and say where viewers leave, why, and the one change to make next time. Works from a YouTube Studio retention export or a screenshot of the graph plus the transcript, compares the video with the channel's own usual numbers, sorts the loss into an early drop, cliffs, a slow slide and skipped or replayed parts, and ties each to the exact line being said. Use when asked why viewers drop off, to analyse a retention graph, about low watch time or average view duration, why a video or Short flopped, viewed versus swiped away, or how to improve audience retention. Not for a whole channel review (use youtube-channel-audit).
metadata:
  version: 1.1.0
---

# Video retention review

The retention graph is the most honest feedback a video gets. It shows the second people gave up. This skill reads it against the script and turns it into one change for the next video.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The retention data for the video, as an export or a clear screenshot of the graph with its time axis. The transcript or script with times. The same numbers for the channel's last five to ten videos of the same kind, so there is something to compare with. If the data is missing, do not invent a finding. Say what to export and from where, which in YouTube Studio is the video's Analytics, then Engagement, then audience retention.

## Compare with the channel, not with the internet
There is no retention number that is good everywhere. A 12 minute tutorial and a 30 second Short behave differently, and so do channels. Judge this video against the channel's own median for the same format and length. Say plainly when there are too few past videos to compare.

## Read the curve with the script
When the retention is a file of numbers, let the script do the arithmetic. It needs Python 3 and nothing else.

```
python scripts/read_retention.py retention.csv --usual 65,45,30
```

The file is a CSV with the position in the first column and the share still watching in the second. The position can be seconds, a time such as `1:30`, or a percent of the video with `--length` added. `--usual` takes the channel's own retention at 30 seconds, the midpoint and the end. It prints the three checkpoints against the channel, every cliff and spike after the first 30 seconds with its time and size, and how the loss splits between the opening, the cliffs and the slow slide. A sample to try is `assets/sample-retention.csv`.

The script finds where. It never says why. With only a screenshot, read the same three checkpoints and the events off the graph by eye and say the numbers are estimates.

## The four shapes of loss

| Shape | What it looks like | Usual cause | Where the fix lives |
|---|---|---|---|
| Early drop | A steep fall in the first 30 seconds, deeper than the channel's usual | The opening did not confirm what the title and thumbnail promised, or took too long to start | The package and the first 15 seconds of script |
| Cliff | One sharp step down in the middle | A specific moment, such as an ad read, a tangent, a long setup or an "in conclusion" that told people to go | The line at that time |
| Slow slide | A steady slope steeper than usual | Payoffs too far apart, one picture held too long, repetition | The edit and the beat rhythm |
| Dip and spike | A dip where people skip ahead, a bump where they replay | The dip is skippable. The bump is the part they came for, or a part that was unclear | Cut the dip, learn from the bump |

## How to read it
1. Mark the retention at 30 seconds, at the midpoint and at the end, next to the channel's median for each.
2. List every cliff, dip and spike with its time and size.
3. For each, quote the line being said and say what was on screen at that time. Use the transcript. Do not guess from memory.
4. Name the shape of the biggest loss.
5. If retention is at or above the channel's usual and views are still low, the problem is not in the video. It is the title and thumbnail, or the topic.

| Time | What happened | Line or picture at that time | Likely reason | Confidence |
|---|---|---|---|---|

Mark each reason as likely, possible or a guess. A graph shows where people left, never why, so every reason is a reading to test.

## Shorts
For a Short, read viewed against swiped away first, then how much of the video the average viewer watched. A low viewed share points at the first frame and first line. A good viewed share with a low average points at the middle. A share watched above 100 percent means people replayed, so note what looped.

## One change
Finish with one change to make in the next video, written so it can be checked, such as "start the demo by second 10". Then up to two things that worked and should be kept, and what not to change yet. Twenty fixes at once teach nothing, because nobody can tell which one worked.

## For the video already live
Little can be changed after upload. Say what can. Trim a dead section with the platform's editor, fix the title and thumbnail if the early drop points at the package, add chapters so skippers land on the right part, and pin a comment that points to the best moment.

## Output
The three checkpoint numbers against the channel's median, the table of events, the main shape, the one change, what to keep, what can still be fixed on the live video, and what could not be checked. A full review with the script's output is in `references/review-example.md`.

## Works well with
Send an early drop to `video-hook-writer` and `youtube-title-thumbnail`, a slow slide to `youtube-script-writer`, and a pattern across many videos to `youtube-channel-audit`.
