---
name: video-storyboard
description: Turn a video script into a storyboard a client can approve before anything is filmed, animated or rendered. Gives a frame by frame board with what is seen, the framing, on-screen text, spoken line and sound for each frame, plus an asset list that says where every picture comes from and which frames are costly. Use when asked for a storyboard, a storyboard from a script, a shot list, a visual plan for a video, a storyboard for an explainer, ad, Reel or YouTube video, frames for an animatic, or sign off before a render. Not for choosing the overall look (use video-creative-director).
metadata:
  version: 1.1.0
---

# Video storyboard

A storyboard is the cheapest place to find out a video is wrong. This skill lays the video out frame by frame so a person can say yes, no or change this before any money or render time is spent.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The approved script with times, the platform and aspect, and the direction, meaning the look, colours and caption style. If there is no direction yet, say so, make the plainest choice for each and mark every one as a suggestion to confirm.

## The board
One row a frame. A new frame starts whenever the picture changes, so a beat of the script can hold two or three frames.

| Frame | Time | What is seen | Framing and movement | On-screen text | Spoken line | Sound | Asset |
|---|---|---|---|---|---|---|---|

| Column | Rule |
|---|---|
| Frame | A number and the script beat it belongs to |
| Time | Start to end in seconds. Frames join with no gaps and add up to the script's length |
| What is seen | Who or what, doing what, where. Written so two people would picture the same thing |
| Framing and movement | Wide, medium or close, and what moves, such as a slow push in or a locked frame |
| On-screen text | The exact words, 7 or fewer, and where they sit |
| Spoken line | Copied from the script. The board never rewrites the script without saying so |
| Sound | Voice, music change or one effect. Most frames have none |
| Asset | Where the picture comes from. Filmed, screen recording, stock, drawn, animated or generated |

A filled template is in `references/storyboard-template.md`.

## The four things the board must show
Put these above the frame table, so a person can judge the video in a minute.

1. **Hook.** The first frame, the line on screen and the spoken line, with its length. The point lands before second 3.
2. **Pacing.** Every frame's length, grouped as hook, body and close, with the total against the requested length.
3. **Colours.** Four swatches for background, ink, muted and accent, with the contrast of text on background.
4. **Cuts.** The time and kind of every cut, with the reason for any cut that is not a hard cut.

## The asset list
After the board, list every asset once.

| Asset | Frames | Source | Who makes it | Cost or effort | Rights |
|---|---|---|---|---|---|

- Mark each asset easy, medium or hard to make, and name the two costliest frames, so the person can trim them first.
- Rights says who owns it or which licence covers it. Footage, music, faces and logos all need an answer. Unknown is written as unknown.
- A generated or drawn picture that stands in for something real is labelled as such on the board and in the video.

## Rules
- Never invent footage. If the script needs a shot nobody has, say so and offer what can be made.
- Do not use the same framing in two frames in a row.
- Text stays inside the safe area and never covers a face or the key part of a screen recording.
- The board must work with the sound off. Read only the picture and text columns from top to bottom. If the idea is lost, fix the board.
- Keep a short change log under the board. Each round of feedback gets a line with what changed and who asked.

## Approval comes before the build
Always show the board before any render, generation or filming, whatever else was asked. Ask for one of three answers. Approved, approved with the listed changes, or not yet. Do not start a costly step on silence. If the tool can draw quick stills, add one for each frame, and say plainly that they are sketches and not the final look.

## Output
The four summary blocks, the frame table, the asset list with the costly frames named, the open questions and the approval question.

## Works well with
Take the script from `short-video-scriptwriter` or `youtube-script-writer` and the look from `video-creative-director`. After approval, hand over to `video-filming-guide` for a shoot, or to `animated-explainer-video`, `ai-video-prompts` or `voiceover-and-sound`.
