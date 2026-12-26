---
name: video-pre-publish-check
description: Run the last check on a video before it is posted and give one verdict of publish, fix first or hold. Walks the hook, the mute test, claims and sources, captions, safe areas, length and aspect for each platform, sound levels, rights for music, footage and faces, disclosure of paid or AI generated content, and the title, thumbnail and description. Use when asked to review a video before posting, for a video QA or upload checklist, whether a Short, Reel, TikTok or YouTube video is ready, a final check on an edit, or to review a draft video and say what to fix. Not for reading results after posting (use video-retention-review).
metadata:
  version: 1.1.0
---

# Video pre-publish check

Posting takes a second and cannot be taken back. This check takes a few minutes and catches the faults that cost reach, trust or a takedown.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Watch before you judge.** A finding comes from the frame, the heard line or the read text. The script and the measurements only point at places to look.
- **Quote every fault.** Give the time in the video and the exact words or a plain description of the frame. A fault with no time is not reported.
- **Unseen is not passed.** Anything you could not open, hear or confirm is marked not checked with the reason. It is never passed on trust.
- **Limits are looked up, not remembered.** Platform limits, safe areas and disclosure rules change. Open the platform's own help page and write the date you read it. With no web access, mark the check not checked and name the page to open.
- **Never invent** a source, a licence, a consent or a measurement.
- **People decide claims, rights and disclosure.** This check flags those questions. It does not give legal approval.
- **Nothing is changed or posted.** The person applies the fixes and posts. A copy may be measured, the master file is left alone.

## What you need first

| Item | What it opens up | When it is missing |
|---|---|---|
| The final exported file | Every check | Work from a link or frames and mark areas 8, 9 and 10 not checked |
| The script with sources | Claims, promise and spelling of names | List every claim heard and ask for a source for each |
| The caption file | Reading speed and spelling | Read the burned in captions frame by frame |
| Title, cover or thumbnail, description | Promise and metadata | Mark area 15 not checked |
| Licences and consents | Rights | Mark area 11 not checked. The verdict cannot be publish |
| Where it will be posted and from which kind of account | Format, safe area, music and disclosure | Ask. It changes four areas |
| Brand names, logo files and do not use list | Brand | Use the client's site or last posts and say so |

State at the top of the report which of these you had. When two items disagree, such as a price in the script and another on the end card, show both and ask which is right. Do not choose.

## Pick the case first
The case decides which areas carry the most risk. A video can be more than one.

| Case | Look hardest at | What changes |
|---|---|---|
| Vertical short | Hook, mute, safe area, ending | The first frame is the cover in the feed, so areas 1 and 2 are read on the still as well |
| Long YouTube video | Promise, sound, metadata | Check the first 30 seconds in full, every chapter start and the end screen space |
| Paid ad or boosted post | Claims, rights, disclosure | Organic music rights often do not cover ads. Ask for a licence that names paid use |
| Creator or partner post | Disclosure, rights, brand | The paid relationship must be clear in the video or through the platform's own label |
| Testimonial or case study | Claims, rights | Written consent, the real person, their own words and a result with its conditions |
| AI generated or dubbed | Picture, disclosure, sound | Look at hands, text, faces and objects between shots. Check the label rules |
| Health, money or legal topic | Claims | Every claim needs a source, and a qualified person reads it before posting |
| Script or storyboard only | Promise, hook, claims | Run only the checks that need no picture and list the rest as not checked |

## How to run the check

### Step 1. Measure the file
When the file is on hand, run the script. It needs Python 3, and ffmpeg for the measuring.

```
python scripts/inspect_video.py final.mp4 --ratio 9:16 --length 20 --sheets sheets
```

It prints the shape, length, frame rate, size, codecs, loudness and true peak, then lists black pictures, frozen pictures and silences with their times. It saves a sheet of the first 3 seconds and a sheet of the whole video. Without ffmpeg it says so and measures nothing. Then read the values from the editing tool or mark them not checked.

A listed place is not yet a fault. A half second of silence before a payoff may be planned, and an end card is a frozen picture on purpose.

### Step 2. Go through it five times
One viewing misses faults, because attention goes to the story. Each pass has one job.

1. **Cold, once, on a phone.** Watch it as a stranger would, with no pausing. Write down in one sentence what it promised and what it gave. This is the only honest first impression you get, so do it before reading the script.
2. **Sound off.** Read only the picture and the text. Write the idea again in one sentence and compare.
3. **Picture hidden.** Listen on a phone speaker, then on earphones. Note every word you had to guess.
4. **Slow, frame by frame at every cut, caption change and text card.** Read each word on screen aloud, letter by letter for names and numbers.
5. **Paperwork.** Put the claims, licences, consents, links and labels next to the video.

If you are working from files and cannot play video, open both contact sheets, extract a full size frame at every text card and caption, and read the transcript. Say that the sound was judged from measurements and the transcript, not by ear.

To pull one full size frame at a given second, use this command.

```
ffmpeg -ss 15.4 -i final.mp4 -frames:v 1 frame-15-4.png
```

### Step 3. Fill the fifteen areas
Go in this order. A fault near the top can make the rest pointless. The tick list for each area, with the fault and the fix for every line, is in `references/checks.md`. Work through every line there. The table below is the summary the person reads.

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

An area fails when any line in it fails. An area with a line you could not check is not checked, even when the rest pass. A line that does not apply is left out with its reason.

### Step 4. Look in the places people skip
These hold faults long after the main video is clean.

- The first frame and the last frame as stills. One is the cover by default, the other is where a loop restarts.
- The cover picture in the profile grid, where the edges are cropped.
- Text inside screen recordings, such as names, emails, prices, browser tabs and notifications.
- Reflections, whiteboards, badges, number plates, screens and post on a desk behind the speaker.
- The automatic captions the platform adds on top of the burned in ones.
- The description below the fold, where old links and another video's text stay from a copied upload.
- The version for the second platform. A watermark, a "link in bio" line or a handle from the first one is easy to miss.
- The file name and the caption file name, which some players show.
- The last second of music, which is often cut in the middle of a note.

### Step 5. Give the verdict

| Verdict | When |
|---|---|
| Publish | Every check is pass, or the only faults are small and listed |
| Fix first | A fault that can be fixed today, such as a caption error, a level, a safe area or a broken link |
| Hold | A fault in claims, rights or disclosure, or a promise the video does not keep. These go to a person to decide |

One hold outranks any number of passes. Use the table below for the cases that cause arguments.

| Situation | Verdict | Why |
|---|---|---|
| A claim has no source, and the line can be cut today | Hold until it is cut, then check again | The person must choose between the source and the cut |
| Licences were not sent | Hold | Not checked in rights is not a pass |
| A platform limit could not be looked up | Fix first | Looking it up takes minutes |
| Loudness is off the target and every word is clear | Publish, listed as small | The platform or the viewer can turn it up |
| Two words are lost on a phone speaker | Fix first | The viewer on a phone cannot recover them |
| A misspelled word on screen | Fix first | It cannot be edited in the picture after posting |
| The hook is slow and the deadline is today | Fix first, with the smallest trim that helps | The person decides whether the date matters more |
| Only the script was sent | Fix first at best | Most areas are not checked |

### Step 6. Fix, smallest first
The method for each fault is on its line in `references/checks.md`. Group the fixes so the person can stop after any group and know what is still open.

1. **Outside the video, minutes each.** Title, description, links, cover choice, labels, caption file.
2. **One layer of the edit.** A caption, a text position, a music level, a trimmed greeting.
3. **A new shot, line or track.** A replaced song, a new voice line, a swapped clip.
4. **Needs a person's decision.** A claim to prove or cut, a consent to get, a label to add, a promise to change.

Every new export goes through the script and pass 4 again. A fixed caption can bring back a black frame at the end.

### Step 7. Check again
Re-run the areas that failed, plus areas 8, 9 and 10 on any new export. The job is done when all of these are true.

- [ ] Every area shows pass, or a named person accepted what is left.
- [ ] No line in claims, rights or disclosure is open or not checked.
- [ ] The file that was checked is the file that will be posted, matched by name, length and size.
- [ ] Each platform has its own version checked, not one version assumed to fit all.
- [ ] Every platform rule that was used has the page and the date beside it.
- [ ] Every link was opened from the final description.
- [ ] The upload is saved as private or a draft first, where the platform allows it, and seen on a phone.

## Ask only when the answer changes the work
Ask these together, once, and go on with the rest while you wait.

1. Is this going out as an ad, or with money behind it? Assume organic only, and say the music and claims were checked for that.
2. Did everyone who can be recognised agree to this use? With no answer, the verdict is hold.
3. Is any scene, voice or face made or changed by a tool? With no answer, list the shots that look generated and mark disclosure not checked.
4. Which date or event is it tied to? Assume none.

## Report
The check table stays a table, because it is a score sheet. Everything around it is short bullets.

1. **Verdict** in the first line, with the reason in one sentence.
2. **What was checked.** File name, length, platforms, which passes were done and which items were missing.
3. **The table.** One row for each area with pass, fail or not checked.

   | # | Area | Result | Where | Fix |
   |---|---|---|---|---|

4. **Faults.** One bullet each, in the order to fix them. The time, the exact words or frame, why it matters in one line, and the fix. A fault that touches two areas is written once and named in the other.
5. **For a person to decide.** Each question with your recommended answer.
6. **Still open.** Not checked lines, with what to send so they can be.

For a client who wants the short version, send the verdict, the faults and the questions. A filled report with a hold verdict is in `references/report-example.md`.

## After the first hour
Ask the person to look once after posting, on a phone and signed out.

- [ ] The video plays at full quality. Early playback can be soft while the platform is still processing.
- [ ] The captions show, in the right language, and not twice.
- [ ] Nothing is cropped or covered in the feed, on the profile grid and in full screen.
- [ ] The cover is the chosen one and not a random frame.
- [ ] Every link opens the right page.
- [ ] No copyright or restriction notice sits on the upload.
- [ ] The first comment is pinned, if one was planned.

If a rights or claims fault shows up after posting, set the video to private first and decide second.

## Works well with
Send caption faults to `video-captions`, sound faults to `voiceover-and-sound`, a slow opening to `video-hook-writer` and package faults to `youtube-title-thumbnail` and `youtube-video-seo`. Hand over the fault rows with their times. After a few days, read the results with `video-retention-review`.
