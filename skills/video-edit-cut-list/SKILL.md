---
name: video-edit-cut-list
description: Turn a rough recording into a cut list an editor can follow line by line. Reads the timed transcript, finds silences, filler words, restarts and slow lines with a script, then adds the cuts only a reader can find, such as a tangent or a point made twice, and gives every cut its in and out time, the seconds it saves and how to hide the jump. Use when asked to edit a talking head video, remove dead air, silences, ums or filler words, tighten a rough cut, shorten a video that drags, cut a video down to a length, make a paper edit or an edit decision list from a transcript, or clean up a podcast or screen recording. Not for picking short clips out of a long video (use long-video-to-shorts) or for the look of the edit (use video-creative-director).
metadata:
  version: 1.0.0
---

# Video edit cut list

Most of the work in an edit is deciding what goes. This skill makes those decisions on paper first, from the transcript, so the editor spends the session cutting and not hunting.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Never guess a time.** Every in and out point comes from the timed transcript or from the person who watched the footage.
- **Never change the meaning.** The sentence that gives a claim its limits stays, such as "in our tests" or "for most bikes". Words from two answers are never joined into one that nobody said.
- **The transcript is not the footage.** Anything that depends on the picture, a tone of voice or an action is marked check and not sure.
- **Quote what goes.** Every editorial cut shows the first and last words being removed, so the editor can find it and the person can object.
- **The master is not touched.** This skill writes a list. A person or an editing tool makes the cuts, on a copy.
- **Cuts to a guest go past the guest or the owner** when they remove an opinion, a correction or a condition.

## What you need first

| Item | What it decides | When it is missing |
|---|---|---|
| A transcript with real times, as an `.srt` from the editor or the platform | Everything | With text and no times, say so and ask for the timed file. Offer the editorial read by quote in the meantime |
| The target length | How deep to cut | Cut to where nothing would be missed, and give the length that results |
| The script or outline the recording was meant to follow | What is a tangent and what is a point | Write the outline from the transcript in five lines and ask if it is right |
| Who speaks and how many | Whether pauses belong to a talk between people | Read for question and answer |
| Whether something happens on screen while nobody talks | Which silences are safe | Mark every silence in a demo as check |

Ask only two things when they are not said. Is there a length it must hit, and is there any part that must stay. Otherwise assume neither and say so.

## Pick the case first

| Case | How deep the mechanical cuts go | Watch for |
|---|---|---|
| Talking head, one camera | Default settings | Every cut shows, so each needs a cover |
| Short for a feed | Try `--min-gap 0.5` | Too tight before the payoff |
| Tutorial or demo | Default, every silence is checked against the picture | Hands or a progress bar doing something in the quiet |
| Interview or podcast | Try `--min-gap 1.2` | A thinking pause can be the most honest second in the talk. Two people talking at once |
| Webinar or long recording | Editorial cuts do nearly all the work | Housekeeping, waiting for people, questions nobody can hear |
| Screen recording | Default, plus the waits | Loading, typing, scrolling to find something |
| Voice over with pictures laid on top | Cut freely, since no mouth is seen | The music and the pictures move with every cut |
| Emotional or serious | Editorial only | A silence here is content |

The settings are starting points. Say which you used.

## Two kinds of cut
| Kind | Found by | Examples |
|---|---|---|
| Mechanical | The script, from the times and the words | Silence, a line of pure filler, a sentence started twice, a caption that hangs |
| Editorial | Reading the transcript against the outline | A tangent, a point made twice, a long setup before the point, an apology, a line that only says what comes next |

Do the editorial cuts first. There is no sense in trimming the pauses of a minute that is about to go.

## Step 1. Editorial cuts
Read the whole transcript once without marking anything. Write its point in one sentence. Then read again, and for every span ask what the viewer would miss if it went. If the answer is nothing, it is a cut.

| Cut when | Keep when |
|---|---|
| The same point was already made earlier | The second telling adds the proof or the example |
| It sets up for more than two sentences before the point | The setup is the hook or names who the video is for |
| It drifts to another subject and comes back | The tangent is the part people would quote |
| It says what the video will do instead of doing it | It opens a question the video then answers |
| It apologises, restarts or talks to someone off camera | Never |

The tick list for this read, with the fault and the cut for each line, is in `references/cutting-craft.md`. Work through it section by section on anything over five minutes.

**Look for the real beginning.** In most recordings the strongest first line is said somewhere in the first few minutes and not at the start. Mark it. Moving a line to the front is an edit the person must approve, because it changes the order.

**After every editorial cut, read across the join.** Read the sentence before and the sentence after aloud together. If "it", "that", "so" or "the second one" now points at something that is gone, move the cut or restore the words.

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
| restart | A line that stops unfinished, then is said again in full and goes on | Sure, the first try goes |
| restart | Two lines that open with the same three words | Check, it may be a list or a point made twice |
| slow | A caption far longer than its words need | Check, there is a pause or a mumble inside it |

Use `--min-gap` to change the shortest silence and `--pad` for the quiet left on each side of a cut. The script reads caption times, so a cut is as exact as the transcript. Automatic transcripts drop some fillers. Say that the list is a floor and not the full count.

**Sure means sure from the text. Read every row before passing it on.** These are the ones it gets wrong.

| The script says | It may really be | Do this |
|---|---|---|
| restart, check | A list on purpose, such as "you need a rag" and "you need a pad" | Read both lines. Keep both when each one finishes. Cut the first when the second replaces it |
| restart, sure | A short line that was finished, in a transcript with no full stops, such as "clean the rotor" and then "clean the rotor bolts" | Read both lines |
| silence | A step being done on camera, or a pause before the payoff | Ask or mark check. In a demo, never pass a silence as sure from text |
| silence | Speech the transcript missed, such as a second voice or a quiet word | Listen before cutting anything over three seconds |
| filler | "You know" or "kind of" with a real meaning, such as "you know the noise" | Read it in the sentence |
| slow | A long word, a number read out, or a laugh | Listen |
| nothing | A restart where the wording changed, a cough, a phone, a chair | Found by reading and by ear |

## Step 3. Decide what stays rough
A person who never pauses sounds like a machine. Keep these on purpose.

- The breath before the payoff line and the beat after it.
- A pause where the viewer needs to read the screen or watch a step finish.
- A laugh, a stumble or a reaction that shows a real person, when the channel's voice allows it.
- Any pause inside a demo where the picture is still doing something.
- One or two fillers in a long talk. Removing every one leaves cuts closer together than words.

## Step 4. Hide the jumps
Every cut in a single camera shot makes the picture jump. Give each one a cover, and do not use the same cover twice in a row.

| Cover | Use when |
|---|---|
| Punch in or out by 10 to 20 percent | The speaker stays on screen and the cut is in the middle of a thought |
| B-roll or a screen recording over the cut | The words name something that can be shown |
| A text card or graphic | The cut lands on a new section |
| A plain jump cut | The channel's style is fast and the cut removes a pause only |

How to make each cover look intended, how to place the cut on the sound, and what to do at a bad join are in `references/cutting-craft.md`.

## Step 5. Check the list
- [ ] **In time order**, and no two rows overlap. Merge rows that touch.
- [ ] **The first row is the start.** Everything before the first useful word goes.
- [ ] **The last word is followed by a little quiet**, about half a second, and nothing else.
- [ ] **The sums are right.** Time before, less the time saved, equals time after. Count rows marked check apart.
- [ ] **Every join was read aloud.**
- [ ] **No condition was cut.** Search the removed text for "only", "unless", "about", "in our", "not", "except" and "if".
- [ ] **No answer lost its question.** Someone who starts here knows what is being answered.
- [ ] **What is left still follows the outline**, and nothing refers to a part that is gone.
- [ ] **No cover repeats** in two rows running, and each b-roll cover names a clip that exists or is marked to film.
- [ ] **Cuts close together are looked at again.** Three or more inside ten seconds of talking usually means the passage should be recorded again or covered in full.

## Cutting to a length
When the video must hit a length and the sure cuts are not enough, cut in this order. Whole sections the outline can lose, then examples where two make the same point, then setup lines, then single sentences. Speeding up the voice is the last resort and stays under 10 percent.

| Still over by | Start here |
|---|---|
| More than a third | It is two videos. Offer the split and name both |
| A tenth to a third | One whole section |
| Under a tenth | Second examples and setup lines |
| A few seconds | The end. Most endings run past the last useful line |

Show what each step costs in content and not only in seconds, so the person can choose.

## Output
One table, in time order, with editorial and mechanical cuts together.

| # | Cut from | Cut to | Saves | Kind | Why | Cover | Sure or check |
|---|---|---|---|---|---|---|---|

Then short bullets.

1. The running time before, after the sure cuts, and the distance from the target length.
2. What to cut next if it is still long.
3. The cuts to check by ear, with what to listen for.
4. Anything you could not judge from text, such as a pause that may hold an action on screen.
5. Lines you suggest moving or recording again, apart from the cuts, for the person to approve.
6. The settings used, and that automatic transcripts miss some fillers.

A person or an editing tool makes the cuts. This skill does not touch the video file. A full list with the script's output is in `references/cut-list-example.md`.

## Done when
- [ ] The whole transcript was read and not only the script's rows.
- [ ] Every line in step 5 is ticked.
- [ ] Every editorial cut quotes its words and gives a reason in a few words.
- [ ] Rows that need a listen or a look are marked check.
- [ ] The person knows the length they will get, and what was given up for it.

## Works well with
Run `video-captions` again after the edit, because every cut moves the caption times. Use `voiceover-and-sound` for the mix, `long-video-to-shorts` to pull clips from the finished edit and `video-pre-publish-check` before posting. When the same faults return in every recording, such as slow starts, send the note to `video-filming-guide` so they are fixed at the shoot.
