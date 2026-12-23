---
name: long-video-to-shorts
description: Turn one long video, podcast, webinar or interview into Shorts, Reels and TikToks worth posting. Finds the moments in a timed transcript that stand on their own, ranks them, and for each one gives the exact in and out times, a new first line, on-screen text, the crop plan for vertical, captions and a title. Use when asked to repurpose a video, cut clips from a long video or podcast, make Shorts from a YouTube video, find the best moments or highlights, clip a webinar or interview, or plan a week of short clips from one recording. Not for writing a new short from scratch (use short-video-scriptwriter) or for tightening one whole recording (use video-edit-cut-list).
metadata:
  version: 1.1.0
---

# Long video to Shorts

A long recording holds a handful of moments that work alone. Most do not. This skill finds the ones that do and turns each into a short that makes sense to someone who never saw the original.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
A transcript with times, or the video itself so one can be made. Never guess a time. Also the platforms to post on, who the clips are for, and proof that the footage is the person's own or that they have the right to cut and repost it. Clips from someone else's channel need that owner's written permission.

## What makes a moment stand alone
A span of 15 to 60 seconds passes when all four are true.

| Test | Passes when |
|---|---|
| Opens clean | It starts on a complete thought and does not lean on "as I said" or "that" from earlier |
| One idea | It makes one point, tells one story or shows one result |
| Has a turn | Something changes inside it, such as a question answered, a surprise or a before and after |
| Ends on a line | It stops on a sentence that lands, not in the middle of a thought |

## Find and rank
1. Read the whole transcript once and mark every span that might pass.
2. Test each against the four rules and drop the ones that fail, with the reason.
3. Score the rest from 1 to 5 on three things. How strong the first line is, how well it works with the sound off, and how much it matters to the named viewer.
4. Show the top five, or fewer if fewer pass. Do not pad the list.

| # | In | Out | Length | First line as spoken | Idea | Score | Why it works alone |
|---|---|---|---|---|---|---|---|

## Build each short
For every chosen span give these.

| Part | What to write |
|---|---|
| Trim | The exact in and out times, and any cut inside the span to remove a pause or a tangent |
| New first line | A hook as on-screen text for the first 2 seconds, in different words from what is said. The spoken words are not changed |
| On-screen text | The key fact in 7 words or fewer at the moment it lands |
| Crop plan | What the vertical frame keeps and loses. Say when a slide, a second speaker or a screen share falls outside and how to reframe or stack it |
| Captions | Burned in, checked for names and numbers |
| Ending | The line it stops on, then a loop back to the start or one next step, such as the full video |
| Title | Holds the search words, under 60 characters |

## Do not change the meaning
A cut must not make the speaker say something they did not mean. Keep the sentence that gives a claim its limits. If a guest speaks in the clip, the clip is fair to them. When a short only makes sense with context, put that context on screen.

## A week from one recording
When asked for a plan, spread the clips so no two with the same idea run back to back, lead with the strongest, and link each to the long video. Three to five good clips from an hour is normal. Ten is a sign the bar dropped.

## What this skill does not do
It writes the cut list and the text. A person or an editing tool makes the cuts. To tighten the whole recording first, use `video-edit-cut-list`. Nothing is posted. Lengths and safe areas change, so check each platform's current limits before export.

## Output
The ranked table, a build sheet for each chosen clip, the spans that were dropped with reasons, the posting order and the rights note. A filled sheet is in `references/clip-sheet-example.md`.

## Works well with
Use `video-hook-writer` for a stronger first line, `video-captions` for the caption file, `youtube-video-seo` for the Short's title and description, and `video-pre-publish-check` before posting.
