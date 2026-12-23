---
name: video-captions
description: Make captions and subtitles people can read. Writes or cleans a subtitle file from a transcript, sets the burned in caption style for Shorts, Reels and TikTok with safe areas, and checks an SRT with a script for long lines, captions that flash by, overlaps and reading speed. Use when asked for captions, subtitles, an SRT file, closed captions for YouTube, burned in or animated captions, caption style for a Reel or TikTok, to fix auto captions, to sync or split subtitles, or to translate captions. Not for the post text that sits under a photo or video, and not for writing the script (use short-video-scriptwriter).
metadata:
  version: 1.0.0
---

# Video captions

Most short video is watched with the sound off, so the captions are the script for most viewers. This skill makes them accurate, readable and out of the way.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Two kinds of caption

| Kind | What it is | Use for |
|---|---|---|
| Burned in | Text drawn into the picture, styled as part of the video | Shorts, Reels, TikTok and any feed video |
| Subtitle file | A separate file such as `.srt` that the viewer can turn on | YouTube, courses, long videos and translations |

A long YouTube video gets a subtitle file. A short gets burned in captions, and a subtitle file as well when the platform accepts one.

## What you need first
The final audio or a transcript with times. Never guess timings. If there is only text and no times, say so and ask for the video or an automatic transcript to correct.

## Accuracy pass
Automatic captions get names, numbers and trade words wrong. Fix these in order.

1. Names of people, brands and products, checked against a supplied list.
2. Numbers, units and money.
3. Words that sound alike.
4. Filler such as "um" and repeated starts, which are removed unless they carry meaning.
5. Punctuation, so each caption reads as a phrase.

Captions say what was said. Do not improve the speaker's words. Mark anything you could not make out as `[unclear]` with its time and never fill it with a guess.

## Splitting rules
- Break at the end of a phrase. Never split a name, a number from its unit or "the" from its noun.
- Two lines at most. Keep the top line shorter when the two cannot be equal.
- A caption stays on screen long enough to read and leaves before the next one starts.

| Limit | Wide video | Vertical video |
|---|---|---|
| Characters a line | 42 | 32 |
| Lines | 2 | 2 |
| Reading speed | 17 to 20 characters a second | 17 to 20 characters a second |
| Time on screen | 0.7 to 7 seconds | 0.7 to 7 seconds |

## Check the file with the script
It needs Python 3 and nothing else.

```
python scripts/check_captions.py captions.srt --max-chars 32
```

It prints how many captions it read, the average and fastest reading speed, then every problem with its caption number and time. It finds long lines, more than two lines, captions that are too fast, too short or too long, overlaps, numbering gaps and time lines it cannot read. Fix what it lists and run it again until it prints PASS. A sample with faults to try is `assets/sample-captions.srt`.

## Burned in caption style

| Choice | Rule |
|---|---|
| Words at once | 1 to 2 for fast Reels, or 2 lines of 3 to 5 words for talking videos |
| Position | Centre or lower third, inside the safe area. On a `1080x1920` frame keep about 220 pixels clear at the top and 420 at the bottom |
| Size | Readable on a phone at arm's length. Test on a real phone |
| Contrast | At least 4.5 to 1 against whatever is behind. Add an outline, a shadow or a box when the footage is busy |
| Highlight | One key word a caption in the accent colour, at the moment it is said |
| Font | One font, bold weight, the brand's when it has one |
| Movement | A quick pop or none. Text never slides while it is being read |

Captions never cover a face, the key part of a screen recording or other on-screen text. Platform buttons move, so check the current safe area in the platform's own preview.

## Translation
Translate meaning, not word order, and re-split for the new language, because line lengths change. Keep names and product words as the brand writes them. Have a native speaker read anything that will run as an ad.

## Output
The corrected caption file or text, the checker's result, the list of `[unclear]` spots with times, and for burned in captions the style table filled in. Say what you could not verify, such as a name with no list to check it against.

## Works well with
Use `voiceover-and-sound` for the final read, `youtube-video-seo` when the captions go up with a YouTube video, and `video-pre-publish-check` as the last gate.
