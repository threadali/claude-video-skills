---
name: youtube-video-seo
description: Do the YouTube SEO for one video so it is found in YouTube search and Google. Writes the description with the first two lines that show in search, chapters with timestamps, tags, hashtags, a pinned comment and the end screen plan, checks the chapters with a script, and tests the title and first lines against the three searches the video should win. Use when asked for YouTube SEO, a YouTube description, video description, chapters or timestamps, YouTube tags, hashtags, how to rank a video on YouTube, video SEO, or to optimise an old video that gets no search views. Not for the title and thumbnail (use youtube-title-thumbnail).
metadata:
  version: 1.0.0
---

# YouTube video SEO

YouTube says its search looks at how well the title, tags, description and the video itself match the search, and at how viewers respond. This skill writes the parts you control so they match the words people type.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **No invented demand.** Never state a search volume, a rank or a trend you were not given or did not look up. A search you only think people use is marked proposed.
- **Everything describes this video.** No tag, hashtag, chapter or sentence for a subject the video does not cover.
- **Times come from the final video.** Never guess one. An outline with planned times is not a source.
- **Links are the owner's.** Do not make up an address, a discount code or a playlist. Write `[link to supply]`.
- **Disclosure is not optional.** Paid, gifted, affiliate and realistic generated content is stated plainly, whatever it does to the look of the description.
- **Metadata cannot rescue the video.** When the words of the search are never said or shown, say so. The answer is another search or another video.
- **Nothing is uploaded or changed** on the channel. The person pastes it in.
- **Platform rules are looked up.** Limits and features change. When a rule matters, name the YouTube help page and the date it was read, or mark it not checked.

## What you need first

| Item | What it decides | When it is missing |
|---|---|---|
| The final title | Whether the rest agrees | Work with the draft and say so, or get it from `youtube-title-thumbnail` |
| Transcript or script with times | Chapters, wording, the query test | Write everything but the chapters and leave them marked |
| Length of the video | The last chapter | Ask. The checker needs it |
| The three searches the video should be found for | Title, first lines, chapters | Take three from the script, mark them proposed and go on |
| Links to include | Line 3 and the link block | Leave marked places |
| Paid, gifted or affiliate ties, and generated scenes | Disclosures | Ask. Do not assume none |
| The channel's other videos | Playlist, end screen, links | Ask for the one video this viewer should watch next |

Do not state a search volume you have not been given.

## Pick the case first
Say which this is. A search video answers something people type, so every part below matters. A feed video is found through the home page and suggestions, so spend the effort on the title, thumbnail and first seconds, and keep the metadata short and accurate.

| Case | What to put the effort into |
|---|---|
| Search video, such as a how to, a fix or a comparison | All steps. The query test decides |
| Feed video, such as a story, a challenge or an opinion | First two lines, one true sentence about the subject, next video, disclosures |
| Old video with no search views | The query test first, then "Old videos" |
| Short | "Shorts" below. Little room, few parts |
| Long interview or podcast | Chapters by question. The guest's full name and role in the first lines |
| Product or brand video | The product's exact name and version, what it does, one link. Claims need sources here as well |
| Local business | The place in plain words when the viewer would type it, once |
| Series or course | The same block in every part, with the part number and links to the part before and after |

## Step 1. Choose the three searches
One main search and two close ones. All three want the same answer. When fewer fit the video, use fewer.

- [ ] **People really type it.** Seen in the search box suggestions, in the channel's own search terms, in comments or in customer questions. Note where. A fault when it is a phrase only the trade uses. Take the viewer's words.
- [ ] **The video answers it in full.** Point to the minute. A fault when the search asks "how much" and the video says "how". Drop it.
- [ ] **One intent.** Someone who typed any of the three would be happy with this video. A fault when one wants to buy and another wants to repair. Keep the group that fits.
- [ ] **Narrow enough.** A small channel does better with "squeaky disc brake after rain" than "bike repair". Add the situation.
- [ ] **Not already owned.** Another video on the channel does not aim at the same search. A fault splits the channel against itself. Point this one at a different question, or link the older one to it.
- [ ] **Look at what shows now.** Search it signed out and write down what kind of video fills the first screen, such as short fixes, long guides or products. When the results are all another kind, the search means something else.

With no way to look, mark the searches as proposed and say what to check.

## Step 2. Write the description

| Part | Rule |
|---|---|
| Lines 1 and 2 | What the viewer gets, in the words they would type. Viewers see these lines before they open the rest |
| Line 3 | The one link or resource promised in the video |
| Chapters | The list with timestamps |
| Body | Plain sentences that explain the video, as long as that takes, often 100 to 200 words. Settle what it says first, then use the words of a search where they fit |
| Links | Related videos and playlists on the same channel, then social links |
| Disclosures | Paid promotion, affiliate links and generated content, stated plainly |

Write for a person. A block of keywords is ignored at best and breaks the spam rules at worst. How to write the first two lines, the body and the pinned comment, with weak and better versions, is in `references/metadata-craft.md`. A filled description to copy from is in `references/description-template.md`.

A paid tie does not wait for the bottom. Its line goes where it is seen without opening the description, as well as in the video and in the platform's own setting.

## Step 3. Write the chapters
- The first chapter starts at `0:00`. There are at least three, in order, and each lasts at least 10 seconds. If any of these fail, YouTube shows no chapters.
- Take times from the transcript. Never guess a time.
- Each title is a phrase of 2 to 6 words that a person might search for. "Intro" says nothing, "Why disc brakes squeal" does.
- A chapter starts where a new point starts, not at even intervals.

Check them with the script. It needs Python 3 and nothing else.

```
python scripts/check_chapters.py description.txt --length 6:10
```

It reads every line that starts with a time, prints each chapter with how long it lasts, then PASS or FAIL with the reason. A sample with faults to try is `assets/sample-chapters.txt`.

| It says | Fix |
|---|---|
| First chapter does not start at 0:00 | Move it to `0:00` and name what the opening gives. The hook is part of the first chapter |
| Fewer than three chapters | Split the longest at a real change of point. A video with one point needs no chapters |
| Lasts under 10 seconds | Join it with the next and name the pair |
| Out of order, or starts after the video ends | The times come from an earlier edit. Take them again from the final export |
| Title too long | Cut the verb phrase at the end, keep the object |
| Same title twice | Say what differs |

PASS means the list has the right form. Play each time once, because the script cannot hear whether the point starts there. A line in the body that begins with a time, such as `5:30 is my favourite part`, is read as a chapter. Turn it round.

## Step 4. Tags and hashtags
YouTube says tags play a minimal role, apart from names people often misspell. Use them for spellings, short forms, tool names and the main topic, as many as are true and no more, and never for unrelated or trending words. Hashtags go at the end of the description, three at most. YouTube shows up to three by the title and picks them from all you add, so a few exact ones leave it no poor choice.

- [ ] Each tag would be true if read aloud over the video.
- [ ] Common misspellings of the main name are there, once each.
- [ ] No other channel's or rival's name, unless the video is about them.
- [ ] Each hashtag was opened once. A fault when the page behind it is about something else. Drop it.

## Step 5. The query test
For each of the three searches, fill one row.

| Search | In the title | In lines 1 and 2 | Said in the first 30 seconds | A chapter covers it |
|---|---|---|---|---|

A search with a "no" in the first two columns will not be won by metadata. Change the wording or drop that search.

Meaning counts and not only the same words, so "squeaky brake" and "brake noise when stopping" both answer "brake squeaks". Write the words as found, so the yes can be checked. A "no" in the third column cannot be fixed in a posted video. Note it for the next script.

## Step 6. After the upload

| Step | Why |
|---|---|
| Upload a corrected caption file | Automatic captions can get names and terms wrong, and many viewers read them |
| Add the video to a playlist | Playlists send viewers to the next video and give context |
| Add an end screen and one card | Point to the one video this viewer would watch next. An end screen needs a video of 25 seconds or more and sits in the last 5 to 20 seconds |
| Pin a comment | A question or the promised link, to start replies |
| Name the language | So the right captions and audience are matched |

- [ ] **The end screen covers nothing.** The last seconds have clean space where the cards sit. A fault when a card hides the speaker or the offer. Move the card.
- [ ] **The next video continues this one.** Choose by the question this video leaves open, not by the newest upload.
- [ ] **The card sits where the subject comes up**, not in the first seconds where it sends people away.
- [ ] **Every link was opened** from the live description, signed out, on a phone.
- [ ] **Older videos link here.** The one or two that touch this subject get this link in their description.

The full tick list for the finished set is at the end of `references/metadata-craft.md`.

## Old videos
For a video that gets no search views, run the query test first. Rewrite the first two lines and the chapters, fix the captions, and leave the title alone unless it fails the test. Change one thing at a time and note the date, so the effect can be read later.

| What the numbers say | What it means | Do this |
|---|---|---|
| Few impressions in search | The page does not match what people type, or nobody types it | Searches first, then title and first lines |
| Shown in search and seldom clicked | The words match and the package does not win | Title and thumbnail with `youtube-title-thumbnail` |
| Clicked and left early | It does not answer the search quickly | Metadata will not help. Look with `video-retention-review`. A trim of the opening may |
| Good in search until a date | The answer is out of date, or something better came | Say so at the top of the description and make a new version |
| Search terms you did not aim at | Viewers found another use for it | Aim the first lines at those words, if the video really answers them |

Do not touch a video that already brings steady search views without a reason. Copy its present title and description into the notes first, so the change can be undone.

## Shorts
A Short has little room. Put the search words in the title, one line of description and up to three hashtags. Links in a Short's description or comments cannot be clicked. To send viewers to the long video it came from, set it as the related video in Studio, which needs advanced features on the channel.

## Where these YouTube rules come from
Read on YouTube Help on 26 December 2026. Look again when a rule decides something.

| Rule | Help page |
|---|---|
| Chapters | [Video chapters](https://support.google.com/youtube/answer/9884579) |
| Hashtags | [Hashtags](https://support.google.com/youtube/answer/6390658) |
| Tags | [Tags](https://support.google.com/youtube/answer/146402) |
| Description | [Tips for descriptions](https://support.google.com/youtube/answer/12948449) |
| End screens | [End screens](https://support.google.com/youtube/answer/6388789) |
| Links in Shorts | [Sharing links](https://support.google.com/youtube/answer/13748639) |
| Search | [How YouTube search works](https://support.google.com/youtube/answer/16090438) |

## Output
1. The case and the three searches, each with where it was seen or the word proposed.
2. The description ready to paste.
3. The chapter list with the checker's result.
4. The tags, the hashtags, the pinned comment and the end screen plan.
5. The query test table.
6. Open points. Links to supply, disclosures to confirm and anything you could not check, such as search demand or the live page.

For an old video, show the present text beside the new, with one line for each change on why.

## Done when
- [ ] The searches share one intent, and those nobody has seen people type are marked proposed.
- [ ] The first two lines make sense alone and say what the viewer gets.
- [ ] The checker prints PASS with the real length, and each time was played.
- [ ] No number, link or tie was made up.
- [ ] Every line of the tick list in `references/metadata-craft.md` is ticked or does not apply.
- [ ] For a change to a live video, the old text and the date are saved.

## Works well with
Use `youtube-title-thumbnail` for the package, `video-captions` for the caption file, `video-pre-publish-check` as the last gate and `youtube-channel-audit` when many videos share the same problem.
