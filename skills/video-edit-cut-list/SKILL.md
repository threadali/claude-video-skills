---
name: video-edit-cut-list
description: Turn a rough recording into a cut list an editor can follow line by line. Reads the timed transcript, finds silences, filler words, restarts and slow lines with a script, then adds the cuts only a reader can find, such as a tangent or a point made twice, and gives every cut its in and out time, the seconds it saves and how to hide the jump. Use when asked to edit a talking head video, remove dead air, silences, ums or filler words, tighten a rough cut, shorten a video that drags, cut a video down to a length, make a paper edit or an edit decision list from a transcript, or clean up a podcast or screen recording. Not for picking short clips out of a long video (use long-video-to-shorts) or for the look of the edit (use video-creative-director).
metadata:
  version: 1.0.0
---

# Video edit cut list

Most of the work in an edit is deciding what goes. This skill makes those decisions on paper first, from the transcript, so the editor spends the session cutting and not hunting.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
A transcript of the rough recording with real times, as an `.srt` file from the editor or the platform. The target length if there is one. The script or outline the recording was meant to follow, if one exists. Never guess a time. With text and no times, say so and ask for the timed file.

## Two kinds of cut
| Kind | Found by | Examples |
|---|---|---|
| Mechanical | The script, from the times and the words | Silence, a line of pure filler, a sentence started twice, a caption that hangs |
| Editorial | Reading the transcript against the outline | A tangent, a point made twice, a long setup before the point, an apology, a line that only says what comes next |

Do the editorial cuts first. There is no sense in trimming the pauses of a minute that is about to go.

## Step 1. Editorial cuts
Read the whole transcript once. For every span, ask what the viewer would miss if it went. If the answer is nothing, it is a cut.

| Cut when | Keep when |
|---|---|
| The same point was already made earlier | The second telling adds the proof or the example |
| It sets up for more than two sentences before the point | The setup is the hook or names who the video is for |
| It drifts to another subject and comes back | The tangent is the part people would quote |
| It says what the video will do instead of doing it | It opens a question the video then answers |
| It apologises, restarts or talks to someone off camera | Never |

Never cut the sentence that gives a claim its limits, such as "in our tests" or "for most bikes". A cut must not change what the speaker meant.

## Step 2. Mechanical cuts with the script
It needs Python 3 and nothing else.

```
python scripts/find_cuts.py rough.srt --keep
```

It prints one row for each cut with its in and out time, the seconds saved, the kind and whether it is sure or needs a listen. Then the running time before and after, and with `--keep` the ranges that stay. A sample to try is `assets/sample-rough-cut.srt`.

| Kind | What the script found | Marked |
|---|---|---|
| silence | A gap between two captions of 0.8 seconds or more | Sure |
| filler | A caption that is only filler, such as "um" or "okay so" | Sure |
| filler | Filler inside a line that also has real words | Check, the transcript has no time for single words |
| restart | A line begun, dropped and begun again | Sure, the first try goes |
| slow | A caption far longer than its words need | Check, there is a pause or a mumble inside it |

Use `--min-gap` to change the shortest silence and `--pad` for the quiet left on each side of a cut. The script reads caption times, so a cut is as exact as the transcript. Automatic transcripts drop some fillers. Say that the list is a floor and not the full count.

## Step 3. Decide what stays rough
A person who never pauses sounds like a machine. Keep these on purpose.

- The breath before the payoff line and the beat after it.
- A pause where the viewer needs to read the screen or watch a step finish.
- A laugh, a stumble or a reaction that shows a real person, when the channel's voice allows it.
- Any pause inside a demo where the picture is still doing something.

## Step 4. Hide the jumps
Every cut in a single camera shot makes the picture jump. Give each one a cover, and do not use the same cover twice in a row.

| Cover | Use when |
|---|---|
| Punch in or out by 10 to 20 percent | The speaker stays on screen and the cut is in the middle of a thought |
| B-roll or a screen recording over the cut | The words name something that can be shown |
| A text card or graphic | The cut lands on a new section |
| A plain jump cut | The channel's style is fast and the cut removes a pause only |

## Output
One table, in time order, with editorial and mechanical cuts together.

| # | Cut from | Cut to | Saves | Kind | Why | Cover | Sure or check |
|---|---|---|---|---|---|---|---|

Then four lines. The running time before, the running time after the sure cuts, the distance from the target length, and what to cut next if it is still long. List the cuts to check by ear and anything you could not judge from text, such as a pause that may hold an action on screen.

A person or an editing tool makes the cuts. This skill does not touch the video file. A full list with the script's output is in `references/cut-list-example.md`.

## Cutting to a length
When the video must hit a length and the sure cuts are not enough, cut in this order. Whole sections the outline can lose, then examples where two make the same point, then setup lines, then single sentences. Speeding up the voice is the last resort and stays under 10 percent.

## Works well with
Run `video-captions` again after the edit, because every cut moves the caption times. Use `voiceover-and-sound` for the mix, `long-video-to-shorts` to pull clips from the finished edit and `video-pre-publish-check` before posting.
