---
name: video-captions
description: Make captions and subtitles people can read. Writes or cleans a subtitle file from a transcript, sets the burned in caption style for Shorts, Reels and TikTok with safe areas, and checks an SRT with a script for long lines, captions that flash by, overlaps and reading speed. Use when asked for captions, subtitles, an SRT file, closed captions for YouTube, burned in or animated captions, caption style for a Reel or TikTok, to fix auto captions, to sync or split subtitles, or to translate captions. Not for the post text that sits under a photo or video, and not for writing the script (use short-video-scriptwriter).
metadata:
  version: 1.0.0
---

# Video captions

Some viewers watch with the sound off, and for them the captions are the script. This skill makes them accurate, readable and out of the way.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Never guess a time.** Times come from the final audio or from a transcript made from it.
- **Captions say what was said.** Do not improve the speaker's words, tidy their grammar or soften a claim. Fillers and false starts may go, meaning may not.
- **Never fill a gap with a guess.** A word you could not make out is `[unclear]` with its time.
- **Names are checked, not remembered.** A name with no list or page to check it against goes in the open points.
- **A wrong statement is captioned as spoken** and flagged to the owner. The caption is not the place to correct a price or a date in silence.
- **Keep the original.** Work on a copy of the file and say which version the times belong to.
- **Machine translation is a draft.** It is labelled so until a speaker of the language has read it.

## Two kinds of caption

| Kind | What it is | Use for |
|---|---|---|
| Burned in | Text drawn into the picture, styled as part of the video | Shorts, Reels, TikTok and any feed video |
| Subtitle file | A separate file such as `.srt` that the viewer can turn on | YouTube, courses, long videos and translations |

A long YouTube video gets a subtitle file. A short gets burned in captions, and a subtitle file as well when the platform accepts one. When both exist, only one shows by default, or the viewer sees everything twice.

A subtitle for people who cannot hear also carries sounds that matter and who is speaking. A burned in caption for a feed often skips them. Ask which one is needed when the video is a lesson, a public service or anything a law may cover.

## What you need first

| Item | What it decides | When it is missing |
|---|---|---|
| The final audio, or a transcript with times from it | Everything | With text only, say so and ask for the video or an automatic transcript to correct |
| Whether the edit is locked | Whether to start | Work on spelling and style now, and do the timing after the lock |
| A list of names, brands and trade words | The accuracy pass | Take them from the owner's site and mark each as taken from there |
| Where it will be posted | Line length, position, file or burned in | Do both for a short, a file for a long video |
| The brand's font and colours | Style | Bold plain sans, white with a dark outline or box, as a suggestion |
| Languages | How many files | The spoken language only |

## Pick the case first

| Case | What changes |
|---|---|
| Talking short | Burned in, two short lines, one key word highlighted |
| Fast short, one or two words at a time | The captions are the picture. No second set, and words change on the voice and not before it |
| Long video or course | A file, 42 characters a line, sounds and speaker changes included |
| Interview | Name or dash at every change of speaker, never two people in one unmarked line |
| Demo or screen recording | Captions move up or down for the shots where they would cover the work |
| Fixing automatic captions | Keep the times, repair words, then line breaks, then speed |
| Out of step with the voice | Find the kind of drift first. See `references/caption-craft.md` |
| Translation | New line breaks and often fewer words, since many languages run longer |
| Lyrics or a quoted text | Check the right to show the words |

## Step 1. Accuracy pass
Read with the sound on, one caption at a time. Automatic captions get names, numbers and trade words wrong. Fix these in order.

1. Names of people, brands and products, checked against a supplied list.
2. Numbers, units and money.
3. Words that sound alike.
4. Filler such as "um" and repeated starts, which are removed unless they carry meaning.
5. Punctuation, so each caption reads as a phrase.

- [ ] **Every name** matches the list letter by letter, capitals included. Search the whole file for each wrong form, since a machine makes the same mistake every time.
- [ ] **Every number** was heard again. Fifteen and fifty, a missing "not" and "can" against "can't" change the meaning and look right on the page.
- [ ] **Every sentence makes sense without sound.** Read the text alone from top to bottom. A line that means nothing is a mishearing. Listen again.
- [ ] **Missing speech.** Listen for words with no caption at all, such as a second voice, a quiet question or the last word before a cut.
- [ ] **Sentences are closed.** Automatic files often have no full stops, so two thoughts run together. Add them.
- [ ] **One spelling system** through the whole file, British or American, the owner's choice.
- [ ] **Swearing and slurs.** Captioned as the owner decides, and the same way each time. Ask once.

## Step 2. Split into captions
- Break at the end of a phrase. Never split a name, a number from its unit or "the" from its noun.
- Two lines at most. Keep the top line shorter when the two cannot be equal.
- A caption stays on screen long enough to read and leaves before the next one starts.

| Limit | Wide video | Vertical video |
|---|---|---|
| Characters a line | 42 | 32 |
| Lines | 2 | 2 |
| Reading speed | 17 to 20 characters a second | 17 to 20 characters a second |
| Time on screen | 0.7 to 7 seconds | 0.7 to 7 seconds |

Good and bad breaks side by side, how to time a caption against the voice and against a cut, and how to shorten a line that is too fast are in `references/caption-craft.md`.

## Step 3. Check the file with the script
It needs Python 3 and nothing else.

```
python scripts/check_captions.py captions.srt --max-chars 32
```

It prints how many captions it read, the average and fastest reading speed, then every problem with its caption number and time. It finds long lines, more than two lines, captions that are too fast, too short or too long, overlaps, numbering gaps and time lines it cannot read. Fix what it lists and run it again until it prints PASS. A sample with faults to try is `assets/sample-captions.srt`.

| It says | Do this first | If that is not enough |
|---|---|---|
| Line too long | Break it at a phrase | Split the caption in two at the point where the voice moves on |
| Too many characters a second | Start earlier or end later, into the quiet beside it | Join with the next caption, then drop words that carry nothing |
| On screen too short | Join it with its neighbour | Hold it into the pause that follows |
| On screen too long | End it soon after the voice stops | Split it, when somebody is speaking slowly |
| Overlap | End the first one just before the second starts | Merge them when two people speak at once, each on a line |
| Three lines | Split in two captions | Cut a filler word |
| Numbered wrong | Number the file again from 1 | A gap can mean a lost caption. Listen at that point first |
| Time line not readable | Compare with `00:00:05,000 --> 00:00:06,200` | Save again as plain text in UTF-8 |

PASS means the file can be read. It does not mean the words are right or that they match the voice. The script never hears the audio.

## Step 4. Burned in style

| Choice | Rule |
|---|---|
| Words at once | 1 to 2 for fast Reels, or 2 lines of 3 to 5 words for talking videos |
| Position | Inside the safe area. On a `1080x1920` frame for Reels keep about 270 pixels clear at the top, 670 at the bottom and 65 on each side, so captions sit around the middle and not in the lower third. For Shorts and TikTok start with about 220 at the top and 420 at the bottom, centre or lower third. One file for several platforms takes the Reels figures. Then check the platform |
| Size | Readable on a phone at arm's length. Test on a real phone |
| Contrast | At least 4.5 to 1 against whatever is behind. Add an outline, a shadow or a box when the footage is busy |
| Highlight | One key word a caption in the accent colour, at the moment it is said |
| Font | One font, bold weight, the brand's when it has one |
| Movement | A quick pop or none. Text never slides while it is being read |

Captions never cover a face, the key part of a screen recording or other on-screen text. Platform buttons move, so check the current safe area in the platform's own preview. The Reels figures come from [Meta's guide for Reels ads](https://www.facebook.com/business/ads-guide/update/video/instagram-reels), which asks for 14 percent clear at the top, 35 percent at the bottom and 6 percent on each side. We use them for unpaid Reels too. The 220 and 420 are starting values and not a platform rule. TikTok and Google give theirs as files to download (read 26 December 2026).

- [ ] **Worst shot first.** Test the style on the brightest and the busiest shot, then on the rest. A fault when any letter is lost. Change the whole style and not one caption.
- [ ] **One place.** Captions stay at one height. When a shot forces a move, the whole shot moves and not a single caption.
- [ ] **The highlight means something.** It falls on the noun, the number or the turn. A fault when it lands on "the" or on every word.
- [ ] **Words do not run ahead.** A word that shows before it is said gives away a punch line or a payoff. Hold it back.
- [ ] **All letters exist.** Accents, currency signs and other scripts show correctly in the chosen font. Change the font for the whole video if not.
- [ ] **Line breaks survive.** Editing tools often break lines again on their own. Look at the export and not at the text panel.

## Step 5. Watch it
Checking a file is not watching captions. Do these on the final export.

- [ ] Watch once with the sound off on a phone. Note each caption you did not finish.
- [ ] Watch once with the sound on. Note each caption that is early or late.
- [ ] Look at the first caption, one near the middle and the last. The gap to the voice is the same in all three.
- [ ] Stop on every caption that holds a name or a number.
- [ ] Look at the platform's own automatic captions, and turn them off when they double yours.

## Translation
Translate meaning, not word order, and re-split for the new language, because line lengths change. Keep names and product words as the brand writes them. Have a native speaker read anything that will run as an ad.

- [ ] Idioms are replaced by what they mean. "Piece of cake" becomes "easy".
- [ ] Units, dates and currency follow the owner's choice, converted or kept. A converted figure is checked by hand.
- [ ] The form of address, formal or friendly, is one choice for the whole file.
- [ ] Text drawn in the picture is translated as well, as its own caption or in a second export.
- [ ] Languages written from right to left were looked at in the player, since punctuation often jumps to the wrong end.
- [ ] The checker ran on the translated file. A language that runs longer needs fewer words and not faster captions.

## Output
1. The corrected caption file, or the text when there are no times.
2. The checker's result before and after, with the limits used.
3. A list of corrections to names, numbers and meaning, old and new, with times. Small punctuation fixes are counted and not listed.
4. The `[unclear]` spots with times.
5. For burned in captions, the style table filled in.
6. What you could not verify, such as a name with no list to check it against, and whether you heard the audio or worked from text.

A repaired file with its report is in `references/caption-example.md`.

## Done when
- [ ] The checker prints PASS with the limits for this shape of video.
- [ ] Every line in steps 1, 4 and 5 is ticked or named as not checked.
- [ ] No `[unclear]` is left that the owner could have answered.
- [ ] The file belongs to the final edit. Any cut made after it means doing the times again.
- [ ] The file name holds the video's name, the language and the version.

## Works well with
Use `voiceover-and-sound` for the final read, `video-edit-cut-list` before the captions and never after them, `youtube-video-seo` when the captions go up with a YouTube video, and `video-pre-publish-check` as the last gate.
