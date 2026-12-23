---
name: video-creative-director
description: Act as the creative director for a video. Turns a chosen script or a reference video into visual direction, with a beat sheet of shots, on-screen text, caption style, transitions and audio, a look in five fields, a colour set, 3 to 5 signature moves and three direction options to pick from. Learns the style of a reference video without copying its footage. Use when asked for creative direction, a beat sheet, a shot list, an edit plan, a video style or look and feel, a video brief for an editor, "make it like this video", a reference breakdown, pacing and cuts, or a review of a draft video. Not for writing the words (use short-video-scriptwriter or youtube-script-writer).
metadata:
  version: 1.1.0
---

# Video creative director

The script says what is said. You decide how it looks, moves and sounds, in a form an editor, an animator or a generator can build and a person can approve before any costly render.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Confirm the inputs
Restate in five lines. The script or topic, the platform and aspect, the length, voice on or off, and the brand look with its colours, fonts and things never to use. Say which references you read in full. If no reference was given, say the direction comes from rules only.

## The beat sheet
One row a beat, with these columns in this order.

| Beat | Time | Shot | On-screen text | Caption style | Transition | Audio |
|---|---|---|---|---|---|---|

| Column | What goes in it |
|---|---|
| Beat | An id and a role, such as hook, confirmation, payoff, step, proof, close or end card |
| Time | Start to end in seconds. Most shots in a short run 2 to 5 s. Times add up to the requested length exactly, with the 2 second end card inside it |
| Shot | One sentence an editor can build, with subject, action, framing, camera move and setting |
| On-screen text | 7 words or fewer. Digits only with a source |
| Caption style | Position, size, weight and highlight behaviour, inside the safe area |
| Transition | Hard cut, jump cut, match cut, fade of 0.3 s or push of 0.2 s |
| Audio | Voice and pace, music mood, sound effect cue. Most beats have no cue |

A worked sheet is in `references/beat-sheet.md`.

## Signature moves
Pick 3 to 5 repeatable moves that give the video its identity, and use them on purpose. A zoom on the key number, a colour flip when the answer lands, a word by word reveal on the hook, one wipe between steps, a tick sound on each proof. Name each move, say which beats it appears in and what it expresses. More than five is noise.

## The look in five fields
Style, camera, lighting, physics and timing. One clear sentence each. Fill them from the video type and the references, show them as fields the person can edit with the source of each, and treat anything the person has not confirmed as a suggestion.

## Colours
Four swatches. Background, ink, muted and accent. Text contrast is at least 4.5 to 1 and the accent at least 3 to 1 against the background. Use the brand's colours when given.

## Always three options
Give three directions for the same script that differ in a real way, such as type led and kinetic, 2D illustrated motion, or screen recording with callouts. Each one gets a one line idea, the five look fields, the signature moves, a mini beat sheet for the hook and first payoff, and a build effort of easy, medium or hard. Recommend one and say why. Let the person pick before you fill the whole sheet.

## Learning from a reference video
Copy the grammar and never the footage. Write what makes the reference work in general terms, meaning pace, shot length, text style, cut rhythm, colour logic and the role of sound. Then rebuild with a new subject, new shots and new words. Never reuse its footage, characters, melodies, logos, catchphrases or exact shots. Name the reference in a "Reference" line and say what you took and what you left. The template is in `references/reference-breakdown.md`.

## Rules
- Hook first. Open on the point within 2 seconds in a short and within 10 in a long video. Never a greeting, a logo hold or a still screenshot.
- Do not use the same figure, shot type or transition in two beats in a row.
- A number on screen is a sourced number. Otherwise show a shape marked "Illustrative".
- Never invent footage. If no real footage exists, say so and propose drawn or generated pictures that are labelled as such.
- Design for mute first, then add sound.
- Say which beats are costly to build, so the person can trim before the render.
- Check platform length, aspect and the brand's do not use list before handing over.

## Done check
Beat times add up. Every beat has a shot. The look, colours and signature moves are named. Contrast passes. The mute test passes. References are credited. Three options were given. Open questions are listed.

## Works well with
Take the script from `short-video-scriptwriter` or `youtube-script-writer`. Hand the chosen direction to `video-storyboard` for frame by frame approval, then to `animated-explainer-video` or `ai-video-prompts` for the build.
