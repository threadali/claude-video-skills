---
name: youtube-channel-audit
description: Audit a YouTube channel and bring it down to the one fix that matters most. Reads the channel's promise, its titles and thumbnails as a set, the openings of recent videos, retention, upload rhythm, search setup and what a viewer is asked to do next, using the channel's own numbers, then names one fix, three things that work and what to leave alone. Use when asked for a YouTube channel audit, a channel review, why a channel is not growing, why views dropped, how to grow on YouTube, a YouTube strategy check, or a review of a faceless or brand channel. Not for one video's graph (use video-retention-review).
metadata:
  version: 1.1.0
---

# YouTube channel audit

A channel with thirty problems still has one that holds the rest back. This audit finds it. The result is a single fix to make first, not a list nobody finishes.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Read only.** Nothing is changed on the channel. The owner makes every change.
- **Never ask for a password.** The owner exports the numbers or shares screenshots.
- **Never invent** a number, a trend or a reason. What was not seen is marked not checked with what to send.
- **Watch and read before judging.** The script finds which videos stand out. The reasons come from the titles, the thumbnails and the videos themselves.
- **Quote the evidence.** Each finding names the video, its date and the exact title, line or time in it.
- **The channel is its own yardstick.** No figure from another channel, a tool or a blog decides what is good here.
- **Public pages only** for rivals and for channels the person does not own.
- **Deleting, hiding or renaming** old videos in bulk is never a quick fix. It goes under needs approval with what would be lost.

## What you need first

| Item | What it opens up | When it is missing |
|---|---|---|
| Channel link | Promise, titles, thumbnails, rhythm, next step | Ask. Nothing runs without it |
| Last ten to twenty videos of one format, with title, date, views, impressions, click rate and share watched | Topics, package and retention against the median | Audit what is public and mark the numbers not checked |
| Retention graphs of the three newest videos and of the best one | Openings and retention | Judge the openings by watching and mark retention not checked |
| Where the views come from, by traffic source | Whether this is a search channel or a feed channel | Say which it looks like from the titles and mark it a guess |
| What the channel is for, such as leads, sales or reach | Which fix matters | Ask. A channel for bookings and a channel for reach can need opposite advice |
| Hours the team can spend each week | A rhythm they can keep | Assume the pace of the last three months |

Facts come from the owner's export first, then the public channel, then what the owner says. When the export and the public page disagree, the public count may simply be newer. Say both dates. When the owner's view of the channel and its numbers disagree, show the numbers and ask.

Never invent a number or a finding for a public only audit. Say in the first line that it is limited to public information.

## Pick the case first

| Case | What it changes |
|---|---|
| Fewer than ten videos | Medians mean little. Audit promise, package and openings, and recommend the next five videos as a test |
| Business channel that wants leads | Judge topics by who they bring, not only by views. A small video that brings bookings can be the winner |
| Faceless channel | Check for one recognisable voice, format and look, and for sources and rights in every video |
| Search channel | Old videos keep earning. Look at topics, titles, chapters and the path to a second video |
| Feed channel | Package and openings carry the result. Search setup comes last |
| Mostly Shorts | Read the share who stayed to watch, once called viewed against swiped away, and the first frame. Do not mix with long videos in any median |
| Mixed subjects or languages | Check whether one audience could want both. If not, the promise is the problem |
| Views dropped suddenly | Start with the drop routine below, before the seven checks |

## Step 1. Clean the numbers
Bad comparisons cause bad advice, so do this before reading anything.

- [ ] **Split the formats.** Long videos, Shorts and live streams each get their own table.
- [ ] **Leave out videos that are too young.** A video from this week has not had its chance. As a starting value, use only videos at least 28 days old for views, or compare every video on its first 28 days when the export allows it.
- [ ] **Watch the age effect.** An old search video has had years to collect views. Judge a new one against videos of a similar age.
- [ ] **Mark the odd ones.** Paid promotion, a mention by a large channel, a news event or a video embedded on a busy site. Keep them in the table, leave them out of the lesson.
- [ ] **Read click rate with impressions.** YouTube says it is natural for click rate to be lower when a video gets a lot of impressions, such as on the home page ([help page](https://support.google.com/youtube/answer/7628154), read 26 December 2026). A lower rate on ten times the impressions is a success.
- [ ] **Read share watched with length.** Compare a 4 minute video with other short ones. For a mixed list, use average minutes watched as well.
- [ ] **Check the size of the sample.** Under eight videos in a group, call the median rough and lean on what you see in the videos.

## Step 2. Work out the channel's own numbers
Work out the median views, click rate and share watched for the channel's recent videos of one format. A video at twice the median or more is a winner to learn from. One at half or less is a miss. Compare long videos with long videos and Shorts with Shorts. Do not judge the channel against figures from other channels or from blogs.

With the export saved as a CSV, the script works these out. It needs Python 3 and nothing else.

```
python scripts/channel_numbers.py videos.csv --format long
```

It needs a header row with a title column and a views column. It also reads a publish date, impressions, click rate, share watched and a format column when they are there. It prints the medians, every video against them, the winners and misses, uploads a week and the gaps between uploads. A sample to try is `assets/sample-videos.csv`.

| Video | Views against median | Click rate against median | Share watched against median | What it tells us |
|---|---|---|---|---|

The last column is yours to fill, since the script gives numbers and no reasons. Then read each winner and each miss on three points.

| Click rate | Share watched | Reading |
|---|---|---|
| High | High | Topic, package and video all fit. Make the next one for the same viewer |
| High | Low | The package promised more than the video gave, or the opening wandered |
| Low | High | A good video in a weak package. The cheapest win on the channel, since only the title and thumbnail change |
| Low | Low | Wrong topic for this audience, or a weak version of it. Leave it and move on |

## Step 3. Walk the seven checks
Work in this order. An earlier problem explains the later ones. The full tick list, with the fault and the fix for every line, is in `references/checks.md`.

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

A check is a problem when the fault shows in most of the videos you looked at, or on the channel page itself. One bad video is a note, not a problem.

## Step 4. When views dropped
Run this first when the question is a fall in views. Stop at the first line that explains it.

1. **Is it real?** Compare the same weeks of last year and the same number of days. A holiday, a season or a short month explains many drops.
2. **Which videos lost the views?** Sort by views lost. When one or two old videos carry most of the fall, the channel did not drop, a hit ended.
3. **Which source lost them?** Search down points to a rival video, a dated topic or falling interest. Feed and suggested down points to recent packages and openings.
4. **Did fewer uploads cause it?** Count uploads in both periods.
5. **Impressions or clicks?** Impressions down with a steady click rate means it was shown less. Steady impressions with a lower click rate means the package stopped working.
6. **What changed on the channel in those weeks?** A new topic, format, length, thumbnail style, host or upload day. Line the dates up. This gives a likely cause and not a proof.
7. **Any notice?** Ask whether Studio shows a restriction, a claim or an age limit on the videos that fell.

Write the cause as likely, possible or not known. Do not blame the algorithm. If the data cannot say, say that.

## Step 5. Find the one fix
Ask which problem, if solved, would lift the most videos. The order of the checks is the order of priority when two are close.

| Pattern in the numbers | The fix usually sits in |
|---|---|
| Low impressions on everything | Topics and promise |
| Impressions fine, click rate low | Package |
| Clicks fine, early drop | Openings, or a package that promises too much |
| Good retention, few views | Package and topics |
| Winners and misses with no pattern | Rhythm and focus |
| Views fine, no leads or sales | Next step |

Test the choice with four questions before writing it down.

- [ ] Does it touch the next videos as well as the old ones?
- [ ] Can this team do it with the hours they have?
- [ ] Is there proof on this channel, meaning at least two videos where it already went right?
- [ ] Could the owner tell within three uploads whether it worked?

A no on the third question makes it a test and not a fix. Say so. If two fixes tie, take the one that costs less.

**When you disagree with the owner.** If the owner asks for a new look and the numbers point at topics, say so with the two or three videos that show it, and then give the choice.

## Step 6. Give the fix as steps, smallest first
A fix is not "improve thumbnails". It is what to do, on which videos, by when.

1. **This week, no filming.** New title and thumbnail on up to three videos that have good retention and weak clicks. One playlist for the winners. End screens on the winners that point to each other. A clear about line.
2. **The next three uploads.** The one fix, written as a rule the team can follow, such as "each video answers one question asked at the repair desk".
3. **Later, when the fix has been read.** Format, length, banner, series, search setup of old videos.
4. **Needs approval.** Removing or hiding videos, splitting the channel, renaming it, changing the language, paid promotion.

Methods for each kind of fix are in `references/checks.md` under the check they belong to.

## Ask only when the answer changes the work
1. What should the channel bring? Assume leads for a business and reach for a creator.
2. Which videos had paid promotion? Assume none and mark any odd one.
3. Who picks the topics and how long does one video take to make? Assume the present pace is the most the team can keep.

## Output
The first page is what most owners read, so it comes first. The table of checks is a score sheet and stays a table. The rest is short bullets, and each finding appears once.

1. **The one fix.** One sentence, the evidence for it from the channel's own videos, and what to do on the next three videos.
2. **Three things that work.** Specific, with the video that shows each, so they are kept.
3. **What not to do yet.** The tempting changes that would hide whether the fix worked.
4. **The table** of the seven checks with pass, problem or not checked.
5. **How to tell it worked.** The number to watch and when to look, such as click rate on the next three uploads against the median.
6. **What was not checked** and what to send so it can be.
7. **The numbers.** The script's table with your reading of each winner and miss.
8. **Other problems found.** One line each, parked in order. This keeps them from competing with the fix.

A full audit with the script's output is in `references/audit-example.md`.

## Done when
- [ ] There is one fix, and it is a sentence a person could act on tomorrow.
- [ ] The fix is backed by at least two named videos and their numbers.
- [ ] Every number can be traced to the export or a public page, with the date it was read.
- [ ] Formats were not mixed in any median, and young videos were left out or marked.
- [ ] The three newest videos and the best one were watched for at least the first minute, or openings are marked not checked.
- [ ] Each of the seven checks has a result.
- [ ] The owner knows which number to look at and on which date.
- [ ] Nothing in the report relies on a benchmark from outside the channel.

## The next audit
Three uploads after the fix, run the script again on the new export. Compare those three with the old median, not with a new one that includes them. Better on the chosen number in two of three means keep going. No change means the reading was wrong, so go back to step 5 and take the second pattern. Save each audit with its date, because the next one needs it.

## Works well with
Send a package fix to `youtube-title-thumbnail`, an openings fix to `video-hook-writer`, a retention fix to `video-retention-review`, a topics fix to `video-idea-finder` and a search fix to `youtube-video-seo`. Pass on the one fix, the named videos and the medians.
