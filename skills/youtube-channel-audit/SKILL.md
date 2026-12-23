---
name: youtube-channel-audit
description: Audit a YouTube channel and bring it down to the one fix that matters most. Reads the channel's promise, its titles and thumbnails as a set, the openings of recent videos, retention, upload rhythm, search setup and what a viewer is asked to do next, using the channel's own numbers, then names one fix, three things that work and what to leave alone. Use when asked for a YouTube channel audit, a channel review, why a channel is not growing, why views dropped, how to grow on YouTube, a YouTube strategy check, or a review of a faceless or brand channel. Not for one video's graph (use video-retention-review).
metadata:
  version: 1.1.0
---

# YouTube channel audit

A channel with thirty problems still has one that holds the rest back. This audit finds it. The result is a single fix to make first, not a list nobody finishes.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The channel link. The last ten to twenty videos with title, publish date, views, impressions, click rate and average share watched, which the owner can export from YouTube Studio. The retention graphs of the three newest videos. What the channel is meant to do for the business, such as leads, sales or reach.

With only a public link, say so and audit only what is public, meaning titles, thumbnails, openings, rhythm and descriptions. Mark everything that needs Studio data as "not checked". Never invent a number or a finding. Read public pages only, and never ask for a password.

## The seven checks
Work in this order. An earlier problem explains the later ones.

| # | Check | Look at | A problem looks like |
|---|---|---|---|
| 1 | Promise | Channel name, banner, about text and the last ten titles together | A stranger cannot say who the channel is for and what they get |
| 2 | Topics | Which topics get above the channel's median views and which fall below | Effort spread across topics the audience does not come for |
| 3 | Package | Titles read as a list and thumbnails shrunk to phone size | Every title the same shape, thumbnails that cannot be read small, words repeated between the two |
| 4 | Openings | The first 15 seconds of the three newest videos | A greeting, a logo or a long setup before the point |
| 5 | Retention | Share watched and the shape of the graph against the channel's own median | The same early drop or slide in video after video |
| 6 | Rhythm | Publish dates over the last three months | Bursts and long gaps, or a pace the team cannot keep |
| 7 | Next step | Descriptions, end screens, playlists and pinned comments | A viewer who liked the video is not shown what to watch or do next |

Search setup, meaning descriptions, chapters and captions, is read under check 7 for channels whose views come from search.

## Use the channel's own numbers
Work out the median views, click rate and share watched for the channel's recent videos of one format. A video at twice the median or more is a winner to learn from. One at half or less is a miss. Compare long videos with long videos and Shorts with Shorts. Do not judge the channel against figures from other channels or from blogs.

| Video | Views against median | Click rate against median | Share watched against median | What it tells us |
|---|---|---|---|---|

With the export saved as a CSV, the script works these out. It needs Python 3 and nothing else.

```
python scripts/channel_numbers.py videos.csv --format long
```

It needs a header row with a title column and a views column. It also reads a publish date, impressions, click rate, share watched and a format column when they are there. It prints the medians, every video against them, the winners and misses, uploads a week and the gaps between uploads. A sample to try is `assets/sample-videos.csv`. The last column of the table is yours to fill, since the script gives numbers and no reasons.

## Find the one fix
Ask which problem, if solved, would lift the most videos. The order of the checks is the order of priority when two are close.

| Pattern in the numbers | The fix usually sits in |
|---|---|
| Low impressions on everything | Topics and promise |
| Impressions fine, click rate low | Package |
| Clicks fine, early drop | Openings, or a package that promises too much |
| Good retention, few views | Package and topics |
| Winners and misses with no pattern | Rhythm and focus |
| Views fine, no leads or sales | Next step |

## Output
1. **The one fix.** One sentence, the evidence for it from the channel's own videos, and what to do on the next three videos.
2. **Three things that work.** Specific, with the video that shows each, so they are kept.
3. **What not to do yet.** The tempting changes that would hide whether the fix worked.
4. **The table** of the seven checks with pass, problem or not checked.
5. **How to tell it worked.** The number to watch and when to look, such as click rate on the next three uploads against the median.
6. **What was not checked** and what to send so it can be.

Nothing is changed on the channel. The owner makes the changes. A full audit with the script's output is in `references/audit-example.md`.

## Works well with
Send a package fix to `youtube-title-thumbnail`, an openings fix to `video-hook-writer`, a retention fix to `video-retention-review`, a topics fix to `video-idea-finder` and a search fix to `youtube-video-seo`.
