---
name: youtube-video-seo
description: Do the YouTube SEO for one video so it is found in YouTube search and Google. Writes the description with the first two lines that show in search, chapters with timestamps, tags, hashtags, a pinned comment and the end screen plan, checks the chapters with a script, and tests the title and first lines against the three searches the video should win. Use when asked for YouTube SEO, a YouTube description, video description, chapters or timestamps, YouTube tags, hashtags, how to rank a video on YouTube, video SEO, or to optimise an old video that gets no search views. Not for the title and thumbnail (use youtube-title-thumbnail).
metadata:
  version: 1.0.0
---

# YouTube video SEO

YouTube finds a video through its title, the first lines of its description, its captions and how viewers respond to it. This skill writes the parts you control so they match the words people type.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The final title, the transcript or script with times, the length of the video, the links to include and the three searches the video should be found for. If the searches are not given, propose three from the script and ask the person to confirm them. Do not state a search volume you have not been given.

## Search video or feed video
Say which this is. A search video answers something people type, so every part below matters. A feed video is found through the home page and suggestions, so spend the effort on the title, thumbnail and first seconds, and keep the metadata short and accurate.

## The description

| Part | Rule |
|---|---|
| Lines 1 and 2 | What the viewer gets, in the words they would type. These lines show in search results and above "more" |
| Line 3 | The one link or resource promised in the video |
| Chapters | The list with timestamps |
| Body | 100 to 200 words that explain the video in plain sentences, using the three searches naturally, once each |
| Links | Related videos and playlists on the same channel, then social links |
| Disclosures | Paid promotion, affiliate links and generated content, stated plainly |

Write for a person. A block of keywords is ignored at best and breaks the spam rules at worst. A filled description to copy from is in `references/description-template.md`.

## Chapters
- The first chapter starts at `0:00`. There are at least three, in order, and each lasts at least 10 seconds. If any of these fail, YouTube shows no chapters.
- Take times from the transcript. Never guess a time.
- Each title is a phrase of 2 to 6 words that a person might search for. "Intro" says nothing, "Why disc brakes squeal" does.
- A chapter starts where a new point starts, not at even intervals.

Check them with the script. It needs Python 3 and nothing else.

```
python scripts/check_chapters.py description.txt --length 6:10
```

It reads every line that starts with a time, prints each chapter with how long it lasts, then PASS or FAIL with the reason. A sample with faults to try is `assets/sample-chapters.txt`.

## Tags and hashtags
Tags are a weak signal. Use them for spellings, short forms, tool names and the main topic, about 5 to 15 in all, and never for unrelated or trending words. Hashtags go at the end of the description, three at most, because YouTube shows only the first three above the title.

## The query test
For each of the three searches, fill one row.

| Search | In the title | In lines 1 and 2 | Said in the first 30 seconds | A chapter covers it |
|---|---|---|---|---|

A search with a "no" in the first two columns will not be won by metadata. Change the wording or drop that search.

## After the upload

| Step | Why |
|---|---|
| Upload a corrected caption file | Automatic captions get names and terms wrong, and captions are read as text |
| Add the video to a playlist | Playlists send viewers to the next video and give context |
| Add an end screen and one card | Point to the one video this viewer would watch next |
| Pin a comment | A question or the promised link, to start replies |
| Name the language | So the right captions and audience are matched |

## Old videos
For a video that gets no search views, run the query test first. Rewrite the first two lines and the chapters, fix the captions, and leave the title alone unless it fails the test. Change one thing at a time and note the date, so the effect can be read later.

## Shorts
A Short has little room. Put the search words in the title, one line of description, up to three hashtags and a link to the long video it came from.

## Output
The description ready to paste, the chapter list with the checker's result, the tags, the hashtags, the pinned comment, the end screen plan and the query test table. List anything you could not check, such as search demand or the live page.

## Works well with
Use `youtube-title-thumbnail` for the package, `video-captions` for the caption file and `youtube-channel-audit` when many videos share the same problem.
