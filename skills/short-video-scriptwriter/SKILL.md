---
name: short-video-scriptwriter
description: Write a short video script for YouTube Shorts, Instagram Reels, TikTok, LinkedIn or X, 15 to 90 seconds long, as timed rows of spoken line, on-screen text and shot keywords, with an honest hook in the first 2 seconds, a payoff by second 15 and a loop or one call to action. Always returns 3 options and checks the timing with a script. Use when asked for a Shorts script, Reel script, TikTok script, short form video script, viral video script, voice over script for a short, a script from a blog post, or to rewrite a short script that runs too long. Not for videos over 90 seconds (use youtube-script-writer) or for the visual direction (use video-creative-director).
metadata:
  version: 1.2.0
---

# Short video scriptwriter

Words for a video that works on mute and holds a viewer from the first second to the payoff. The output is a script a person can edit and film, not a finished video.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Before writing
Restate the brief in five lines. Topic and angle, the viewer as a named audience and never "everyone", platform and length, voice on or off, and the facts you are allowed to use. If a number is needed and no source exists, write `[needs source]` where it goes and do not invent it.

## The four timed gates
Every short script passes all four.

| Window | Job | Test |
|---|---|---|
| 0 to 2 s | Hook. One promise in one breath, spoken, shown and written together | Cover the picture and read the line, then cover the line and read the picture and text. Both give the same promise |
| 2 to 5 s | Confirmation. Prove the promise is about this viewer and this video | A stranger can say what the video is about and who it is for |
| 5 to 15 s | Payoff starts. The first real value, result or reveal arrives here | Something concrete is on screen by second 15, such as a step, a result or a sourced number |
| Last 2 to 5 s | Loop or call to action. Close the opened question, then one next step or a line that leads back to the start | One clear action. No "smash like" and no recap of the video |

The hook beat ends at second 2 and holds 6 spoken words at most, because a person speaks about 3 words a second. Do not stretch it to 3 seconds.

## Hook families
Use a different family for each of the 3 options.

| Family | Shape |
|---|---|
| Named audience | "If you run a bike shop, watch this." It excludes people on purpose |
| Curiosity gap | A specific puzzle with a stated answer time. The gap must close inside the video |
| Result first | Show the end result in second 1, then how |
| Stakes | The measured cost of doing nothing, as a number with a source. No fear wording |
| Contrarian | The common belief in one clause, then the sourced fact that cuts against it |
| Before and after | Two real states with the change between them |

For more hook options on one idea, hand over to `video-hook-writer`.

## Output is rows, never paragraphs
Each option is one table with these columns.

| Beat | Time | Spoken line | On-screen text | Shot keywords |
|---|---|---|---|---|

- The spoken line is a full sentence with one idea, read aloud at 2.5 to 3 words a second. If it needs a breath in the middle, split it.
- On-screen text is the shortest form of the key fact, 7 words or fewer. It adds to the voice and never repeats it word for word.
- Numbers are digits on screen and words in the voice. Every number has a source, otherwise it is marked `[needs source]`.
- Shot keywords are 2 to 5 plain words an editor or an image tool can search or build, such as "hand crossing out form boxes". No camera jargon.
- The last beat is a 2 second end card with no words, and it sits inside the requested length.
- Text and picture carry the whole idea with the sound off.
- Add a title line and a cover text of 2 to 5 words.

Story shapes by length and notes for each platform are in `references/story-shapes.md`.

## Always give 3 options
Three scripts with the same facts and angle, each with a different hook family and a different way in. Three rewordings do not count. Mark the one you recommend and say why in one line. Do not blend them.

## Check the timing with the script
Save the options as markdown and run the checker. It needs Python 3 and nothing else.

```
python scripts/check_script.py my-script.md --length 20
```

It reads each table and reports seconds, spoken words and words a second for every beat, then PASS or FAIL for each option. It fails a hook that runs past second 2 or past 6 words, any beat faster than 3 words a second, on-screen text over 7 words or copied from the voice, gaps between beats, a payoff after second 15, an end card with words and a total that misses the requested length. Fix what it reports and run it again before handing over. A sample to try is `assets/sample-script.md`.

## Honesty rules
- Never invent experience. No "I tried this for 30 days" and no "so this just happened" unless a named person supplied the real story. A made up story is labelled as made up in the first 3 seconds.
- No fake urgency, no invented or rounded up statistics, no fear or shame bait, no copied catchphrases.
- A chart with no real data says "Illustrative" on screen.
- Do not promise outcomes.
- Sound like a person talking to a peer. Contractions are fine. Cut any closing line that only restates the video.

## Before handing over
Run `references/checks.md`. Word count fits the length, every claim maps to a source or `[needs source]`, the three hooks use three families, the mute test passes and the loop is closed. If a script cannot pass, say which check failed and fix it. Do not deliver it with a caveat.

## Works well with
Hand the chosen option to `video-creative-director` for the look and the beat sheet, then to `video-storyboard` for approval. Use `video-filming-guide` to set up the shoot. Use `video-captions` for the caption file and `video-pre-publish-check` before posting.
