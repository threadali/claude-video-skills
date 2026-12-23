---
name: video-pre-publish-check
description: Run the last check on a video before it is posted and give one verdict of publish, fix first or hold. Walks the hook, the mute test, claims and sources, captions, safe areas, length and aspect for each platform, sound levels, rights for music, footage and faces, disclosure of paid or AI generated content, and the title, thumbnail and description. Use when asked to review a video before posting, for a video QA or upload checklist, whether a Short, Reel, TikTok or YouTube video is ready, a final check on an edit, or to review a draft video and say what to fix. Not for reading results after posting (use video-retention-review).
metadata:
  version: 1.1.0
---

# Video pre-publish check

Posting takes a second and cannot be taken back. This check takes a few minutes and catches the faults that cost reach, trust or a takedown.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The final video or a link to it, the script, the caption file, the title, thumbnail and description, the list of sources for any claim, and where it will be posted. Say which of these you had. Anything you could not see is marked "not checked" and never passed on trust.

## The checks
Go in this order. A fault near the top can make the rest pointless.

| # | Area | Pass when |
|---|---|---|
| 1 | Promise | The first seconds deliver what the title and thumbnail promise |
| 2 | Hook | The point lands by second 2 in a short and by second 10 in a long video. No greeting or logo first |
| 3 | Mute | With the sound off, picture and text still carry the idea |
| 4 | Eyes closed | With the picture hidden, the voice still makes sense |
| 5 | Claims | Every number, result and quote has a source. Testimonials and before and afters are real. Illustrative charts say so |
| 6 | Captions | Names, numbers and terms are right. Two lines at most. Nothing covers a face or key detail |
| 7 | Safe area | Text and faces sit clear of the platform's buttons and captions, checked in the platform's own preview |
| 8 | Format | Aspect, length, resolution and file size fit each platform's current limits |
| 9 | Sound | Voice is clear on a phone speaker. Music sits under the voice. No clipping |
| 10 | Picture | No black frames, flashes, stray frames at cuts, spelling errors on screen or leftover placeholder text |
| 11 | Rights | Music, footage, fonts and images are owned or licensed for this use. Every person shown has agreed |
| 12 | Disclosure | Paid promotion, affiliate links and realistic generated or altered content are labelled the way the platform requires |
| 13 | Brand | Names, logo, colours and the do not use list are respected |
| 14 | Ending | One next step, an end card inside the length, no recap |
| 15 | Metadata | Title, thumbnail, description, chapters, tags and links are final and the links work |

## How to report
One row for each check with pass, fail or not checked, the time in the video where the fault is and the fix.

| # | Area | Result | Where | Fix |
|---|---|---|---|---|

## The verdict

| Verdict | When |
|---|---|
| Publish | Every check is pass, or the only faults are small and listed |
| Fix first | A fault that can be fixed today, such as a caption error, a level, a safe area or a broken link |
| Hold | A fault in claims, rights or disclosure, or a promise the video does not keep. These go to a person to decide |

One "hold" outranks any number of passes. Give the verdict in the first line, then the table, then the fixes in the order to do them. A filled report with a hold verdict is in `references/report-example.md`.

## Rules
- Platform limits, safe areas and disclosure rules change. Check the platform's current help page and say the date you checked. Do not rely on a remembered number.
- This check does not approve legal questions. It flags them for a person.
- A draft seen only as a script or storyboard can pass only the checks that do not need the picture. Say which were skipped.
- Nothing is posted by this skill. The person posts.

## After the first hour
Ask the person to look once after posting. The video plays, the captions show, the links work, the first comment is pinned and nothing was cropped by the platform.

## Works well with
Send caption faults to `video-captions`, sound faults to `voiceover-and-sound` and package faults to `youtube-title-thumbnail` and `youtube-video-seo`. After a few days, read the results with `video-retention-review`.
