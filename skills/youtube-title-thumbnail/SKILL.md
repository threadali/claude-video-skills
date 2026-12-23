---
name: youtube-title-thumbnail
description: Write YouTube titles and thumbnail briefs as one package that earns the click and keeps its promise. Gives ten titles cut to the best three, three thumbnail concepts with the words, the picture and the layout, a check that title and thumbnail say one thing in different words, and a plan to test them. Use when asked for a YouTube title, video title ideas, a thumbnail idea, thumbnail text, a clickable title, better click through rate or CTR, to fix a video with low impressions or clicks, or a cover and title for a Short or Reel. Not for the description, tags and chapters (use youtube-video-seo).
metadata:
  version: 1.1.0
---

# YouTube title and thumbnail

People decide on the title and thumbnail together, in about a second, at the size of a postage stamp. This skill writes them as one unit that makes one promise the video keeps.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
What the video delivers, in one sentence. Who it is for. The three searches it should be found for, if it is a search video. What can be shown in a picture, such as a face, a result, a product or a screen. The channel's last ten titles, so the new one does not repeat their shape.

Never promise in the package what the video does not deliver. A click that ends in a swipe away teaches the platform to stop showing the video.

## Decide where the views come from

| Source | The title must | The thumbnail must |
|---|---|---|
| Search | Hold the words people type, near the front | Confirm the topic at a glance |
| Home feed and suggested | Open a question worth a click | Carry the feeling and the stakes |

Most videos lean one way. Say which, and write for it.

## Titles
- The promise sits in the first 40 characters, because feeds cut titles short. The whole title stays under 60.
- A number, a name or a date beats an adjective.
- One idea. If it needs "and", it is two videos.
- At most two words in capitals, and no row of symbols.
- Say it the way the viewer would say it to a friend.

Write ten titles across at least four of these shapes, then keep three.

| Shape | Example |
|---|---|
| How to with a result | How to stop a squeaky disc brake in 5 minutes |
| Question the viewer has | Why do my bike brakes squeal when it rains? |
| Mistake | The brake cleaning mistake that makes the squeal worse |
| Number or list | 3 causes of brake squeal and the fix for each |
| Test or comparison | Rubbing alcohol or brake cleaner, which stops the squeal? |
| Story with a result | I fixed 40 squeaky brakes, here is what worked |

A story title needs a true story. If nobody fixed 40 brakes, that title is not offered.

Check the ten with the script before choosing. It needs Python 3 and nothing else.

```
python scripts/check_titles.py titles.txt --search "squeaky disc brake"
```

The file holds one title a line. The script prints each title's length and its first 40 characters, fails a title over 60 characters, with more than two words in capitals or with a row of symbols, notes a title joined by "and", and with `--search` says whether the search words are there and inside the first 40. A sample to try is `assets/sample-titles.txt`.

Show the top three with character counts, the shape of each and one line on why it made the cut.

## Thumbnails
Give three concepts. For each, fill this brief so a designer or an image tool can make it.

| Part | Rule |
|---|---|
| Words | Three or four at most, in different words from the title. Many strong thumbnails have none |
| Subject | One thing the eye lands on first, large |
| Feeling | What the viewer should feel, shown by a face, a contrast or a result |
| Layout | Where the subject and the words sit. Keep the bottom right corner clear, because the time stamp covers it |
| Colours | Two or three, with strong contrast between subject and background |
| Small size test | Still readable at the width of a thumb on a phone |

## The pairing check
Read each title with each thumbnail and fill the table.

| Check | Pass when |
|---|---|
| One promise | Together they make one promise, not two |
| No repeat | The thumbnail does not repeat the title's words |
| Curiosity | One of them opens a question and the other grounds it |
| Kept | The video delivers it inside the first 30 seconds or says when it will |
| Honest | No fake faces of shock, no circles and arrows at nothing, no result the video does not show |

## Test plan
Recommend one pairing and one challenger. If the channel has YouTube's test and compare feature, run the two there and let it finish. If not, publish the first choice, note impressions and click rate after the first days, and swap only one element at a time. Judge against the channel's own usual numbers and not against a figure from a blog.

## Shorts and Reels
The feed shows little or no thumbnail, so the first frame does that job. Give a cover text of 2 to 5 words for the profile grid and a title that holds the search words.

## Output
The source the package is written for, ten titles, the top three with counts and reasons, three thumbnail briefs, the pairing table, the recommended pair with a challenger and the test plan. A full package with the script's output is in `references/package-example.md`.

## Works well with
Use `video-hook-writer` so the first seconds keep the promise, `youtube-video-seo` for the description and chapters, and `video-retention-review` when clicks are good and watch time is not.
