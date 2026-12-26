---
name: video-retention-review
description: Read a video's audience retention and say where viewers leave, why, and the one change to make next time. Works from a YouTube Studio retention export or a screenshot of the graph plus the transcript, compares the video with the channel's own usual numbers, sorts the loss into an early drop, cliffs, a slow slide and skipped or replayed parts, and ties each to the exact line being said. Use when asked why viewers drop off, to analyse a retention graph, about low watch time or average view duration, why a video or Short flopped, viewed versus swiped away, or how to improve audience retention. Not for a whole channel review (use youtube-channel-audit).
metadata:
  version: 1.1.0
---

# Video retention review

The retention graph is the most honest feedback a video gets. It shows the second people gave up. This skill reads it against the script and turns it into one change for the next video.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **No data, no finding.** Never invent a retention number or a reason. When the data is missing, say what to export and stop there.
- **The graph says where, never why.** Every reason is a reading to test, marked likely, possible or a guess.
- **Read the moment itself.** For every event, open the video or transcript at that time and quote the exact words and the picture. Do not explain a drop from memory or from a type of video.
- **Look a little before the drop.** People decide to leave, then leave. The cause usually sits in the few seconds before the fall shows.
- **The channel is the yardstick.** No outside benchmark is used, and none is quoted.
- **One change for the next video.** Everything else is parked.
- **Nothing is edited on the live video** by this skill. The owner decides, because YouTube says changes saved in the Studio editor cannot be undone ([help page](https://support.google.com/youtube/answer/9057455), read 26 December 2026).

## What you need first

| Item | What it opens up | When it is missing |
|---|---|---|
| Retention for this video, as an export or a clear screenshot with its time axis | Everything | Stop. Say what to export and from where, which in YouTube Studio is Content, then the video's Analytics, then the audience retention report on the Overview or Engagement tab. It can take a day or two to fill |
| Transcript or script with times | The reason for each event | Ask for it, or watch the video at each time. Without either, list the times and leave the reasons empty |
| The same numbers for the last five to ten videos of the same kind and length | Whether a drop is unusual | Say plainly that the comparison is missing, and call nothing good or bad |
| Impressions, click rate and traffic sources | Whether the package or the video is at fault | Do not judge the title and thumbnail |
| The title and thumbnail as they were in the first days | Whether the opening kept the promise | Ask if they were changed, and when |

When the script and the transcript disagree, trust the transcript, since it is what viewers heard. When the graph's time axis and the transcript drift apart, check that both come from the same version of the video. A trim after upload shifts one of them.

## Pick the case first

| Case | Read it this way |
|---|---|
| How to or tutorial | People skip to their step. Dips and spikes are normal, so judge whether each step can be found and followed |
| Talking head, essay or opinion | A smooth slope is the goal. Look at cliffs and at stretches with one idea and one picture |
| List | Each item is a door out. Compare the fall at each item's start and see which one held |
| Story | One loop carries it. A cliff often marks the moment it was answered too soon |
| Review or comparison | Many jump to the verdict. A spike there is success, and the question is whether to bring it forward |
| Short, Reel or TikTok | Read the choice to watch or swipe first, then the average share watched, then replays |
| Live stream or webinar replay | The early part is often waiting and greetings. Judge the first minute of real content |
| Fewer than a few hundred views | The curve is rough. Read only the opening and the largest event, and mark both as possible |

## Compare with the channel, not with the internet
There is no retention number that is good everywhere. A 12 minute tutorial and a 30 second Short behave differently, and so do channels. Judge this video against the channel's own median for the same format and length. Say plainly when there are too few past videos to compare.

- [ ] **Like with like.** Same format, and a length within about a third of this one, as a starting value. A wider spread makes the midpoint and the end useless.
- [ ] **Median, not average.** One hit pulls an average up.
- [ ] **Similar traffic.** People who find a video on the home feed may leave sooner than people who know the channel. When the sources differ a lot, say it beside the gap.
- [ ] **Same age.** Compare the first weeks with the first weeks when the data allows.

## Step 1. Get the numbers
When the retention is a file of numbers, let the script do the arithmetic. It needs Python 3 and nothing else.

```
python scripts/read_retention.py retention.csv --usual 65,45,30
```

The file is a CSV with the position in the first column and the share still watching in the second. The position can be seconds, a time such as `1:30`, or a percent of the video with `--length` added. `--usual` takes the channel's own retention at 30 seconds, the midpoint and the end. It prints the three checkpoints against the channel, every cliff and spike after the first 30 seconds with its time and size, and how the loss splits between the opening, the cliffs and the slow slide. A sample to try is `assets/sample-retention.csv`.

The script finds where. It never says why. It does not list steps inside the first 30 seconds, so read that part from the rows yourself.

With only a screenshot, do this.

1. Find the top and the bottom of the scale. They are not always 100 and 0.
2. Read the values at 30 seconds, the midpoint and the end.
3. Mark each sharp step and each bump with its time from the axis.
4. Round to the nearest five and say the numbers are estimates.

## Step 2. Mark the video
Before looking for causes, write the plan of the video beside the curve, taken from the transcript.

| Time | Part | What it promises or gives | Picture |
|---|---|---|---|

Mark where the hook ends, where the first useful thing is given, each new section, each ask or sponsor, the place where the title's question is fully answered and the first word that sounds like an ending. Most events fall on one of these marks.

## Step 3. List the events
1. Mark the retention at 30 seconds, at the midpoint and at the end, next to the channel's median for each.
2. List every cliff, dip and spike with its time and size.
3. For each, quote the line being said and say what was on screen at that time. Use the transcript. Do not guess from memory.
4. Name the shape of the biggest loss.
5. If retention is at or above the channel's usual and views are still low, the problem is not in the video. It is the title and thumbnail, or the topic.

| Time | What happened | Line or picture at that time | Likely reason | Confidence |
|---|---|---|---|---|

| Confidence | Use it when |
|---|---|
| Likely | The line or picture explains it, and the same thing happened in another video on the channel |
| Possible | The line or picture explains it, seen once |
| Guess | Nothing stands out at that time, or the views are few |

## Step 4. Name the shape of the loss

| Shape | What it looks like | Usual cause | Where the fix lives |
|---|---|---|---|
| Early drop | A steep fall in the first 30 seconds, deeper than the channel's usual | The opening did not confirm what the title and thumbnail promised, or took too long to start | The package and the first 15 seconds of script |
| Cliff | One sharp step down in the middle | A specific moment, such as an ad read, a tangent, a long setup or an "in conclusion" that told people to go | The line at that time |
| Slow slide | A steady slope steeper than usual | Payoffs too far apart, one picture held too long, repetition | The edit and the beat rhythm |
| Dip and spike | A dip where people skip ahead, a bump where they replay | The dip is skippable. The bump is the part they came for, or a part that was unclear | Cut the dip, learn from the bump |

Then open `references/causes-and-fixes.md`, find the section for that shape and go through its lines against the transcript. Each line has what to look for and the fix, for the next video and for the live one. Go through the other shapes only for events you listed.

Two shapes together need a choice. Take the one that sits earlier, since everybody who left early never saw the later part. The exception is an opening at the channel's usual with a cliff that costs more than the rest of the body.

## Step 5. Is it the video at all?

| Click rate against usual | Retention against usual | What it says | Next |
|---|---|---|---|
| Lower | Same or higher | People who came were happy, too few came | `youtube-title-thumbnail` |
| Higher | Lower early | The package promised something else | Match the opening to the title, or the title to the video |
| Same | Lower | The video lost them | The one change below |
| Same | Same, few impressions | It was shown to few people, or few want the topic | `video-idea-finder` |
| Higher | Higher | It works | Write down what was different and repeat it |

With no click data, leave this step as not checked.

## Shorts
For a Short, read the share who stayed to watch first, which older reports call viewed against swiped away, then how much of the video the average viewer watched. A low viewed share points at the first frame and first line. A good viewed share with a low average points at the middle. A share watched above 100 percent means people replayed, so note what looped.

- [ ] **First frame.** Look at it as a still. A black, blurred or empty frame explains a low viewed share before any word does.
- [ ] **Point by second 2.** Write the words said by then. If a stranger could not name the subject, that is the change.
- [ ] **Answer too early.** When the fall starts right after the answer, there was nothing left to stay for. Show the result early and hold back the how.
- [ ] **Answer too late.** When the fall is steady from second 3, the middle is setup. Move the first step forward.
- [ ] **The end is visible.** A goodbye, a logo or falling music tells people to swipe. End on the last useful word.
- [ ] **Replays.** Check whether they come from a clean loop or from text that left too fast. The second is a fault that looks like a win.

## One change
Finish with one change to make in the next video, written so it can be checked, such as "start the demo by second 10". Then up to two things that worked and should be kept, and what not to change yet. Twenty fixes at once teach nothing, because nobody can tell which one worked.

A good change passes these lines.

- [ ] It names an action and a time or a count, not a quality such as "be more engaging".
- [ ] It answers the biggest loss and not the easiest one.
- [ ] It can be done in the next video, whatever the topic is.
- [ ] The number that will show it is named, with its present value, such as 48 percent at 30 seconds.
- [ ] It does not cut the part people replayed.

## For the video already live
Little can be changed after upload. Say what can, quickest first.

1. **Pin a comment** that points to the best moment.
2. **Add or correct chapters**, so skippers land on the right part instead of leaving.
3. **Fix the title and thumbnail** if the early drop points at the package. Change one, note the date.
4. **Trim a dead section** with the platform's editor. Ask first. A saved trim on YouTube cannot be undone, so keep a copy of the original. Check how it treats captions, chapters and end screens on the platform's help page.
5. **Cut a new Short** from the replayed moment with `long-video-to-shorts`.

Uploading the video again loses its views, comments and links. Advise it only for a serious fault, and let the owner decide.

## Ask only when the answer changes the work
1. Was the title or thumbnail changed after posting? Assume no.
2. Was the video promoted with ads or sent to an email list? Assume no, and say that either one bends the curve.
3. Which past videos count as the same kind? Pick by format and length, and list the ones you used.

## Output
The events stay in a table, since they are data. The rest is short bullets with each finding once.

1. **The answer in one line.** Where the video lost people and the one change.
2. **Three checkpoints** against the channel's median, and how many videos that median comes from.
3. **The table of events** with the quoted line and the confidence.
4. **The main shape** and why it was chosen over the others.
5. **One change for the next video**, with the number that will show it.
6. **Keep.** Up to two things.
7. **Do not change yet.**
8. **For the live video.** What can still be done, in order.
9. **Not checked**, with what to send.

A full review with the script's output is in `references/review-example.md`.

## Done when
- [ ] Every number comes from the export or is marked as an estimate.
- [ ] Every event has a time, a quoted line or a described frame, and a confidence.
- [ ] The seconds before each cliff were read and not only the second of the fall.
- [ ] The comparison names the videos it used, or says there was none.
- [ ] There is one change, and a person could tell from the next graph whether it worked.
- [ ] No reason is stated as fact.

## After the next video
Run the same review on it and compare the one checkpoint you named. Better means the change becomes a habit, so add it to the script template. The same means the reason was wrong, so take the next event on the list. Judge on two or three videos, because one can be lifted or sunk by its topic.

## Works well with
Send an early drop to `video-hook-writer` and `youtube-title-thumbnail`, a slow slide to `youtube-script-writer`, and a pattern across many videos to `youtube-channel-audit`. Pass on the event table and the quoted lines.
