---
name: youtube-title-thumbnail
description: Write YouTube titles and thumbnail briefs as one package that earns the click and keeps its promise. Gives ten titles cut to the best three, three thumbnail concepts with the words, the picture and the layout, a check that title and thumbnail say one thing in different words, and a plan to test them. Use when asked for a YouTube title, video title ideas, a thumbnail idea, thumbnail text, a clickable title, better click through rate or CTR, to fix a video with low impressions or clicks, or a cover and title for a Short or Reel. Not for the description, tags and chapters (use youtube-video-seo).
metadata:
  version: 1.1.0
---

# YouTube title and thumbnail

People decide on the title and thumbnail together, in about a second, at the size of a postage stamp. This skill writes them as one unit that makes one promise the video keeps.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- Never promise in the package what the video does not deliver. YouTube says a misleading title can make viewers stop watching, which can hurt how the video is found.
- **Numbers, results and stories in a title are true** and are in the video. A figure the person has not supplied is not used.
- **No real person's face or a brand's logo** in a way that suggests they took part or approve.
- **No copying** another channel's title or picture. A shape can be shared, the words and the scene cannot.
- **Search volumes and click rates are never guessed.** Use what the person exports, or say not checked.
- **Nothing is changed on a live video** by this skill. The owner makes the change and notes the date.
- One warning, openly given, when the person wants a misleading package. Then offer the strongest honest one. The person decides.

## What you need first

| Item | Why | When it is missing |
|---|---|---|
| What the video delivers, in one sentence | It sets the limit of the promise | Read the transcript and write it, then have it confirmed |
| The finished video, transcript or script | The picture and words must be found in it | Work from the brief and mark kept as not checked |
| Who it is for | It decides words and picture | Take it from the script's first minute |
| The three searches it should be found for, if it is a search video | Title words | Propose three from the script and mark them unconfirmed |
| What can be shown in a picture, such as a face, a result, a product or a screen | The concepts | Take stills from the video and list what is there |
| The channel's last ten titles and thumbnails | So the new one does not repeat their shape | Open the public channel page, or say it was not compared |
| Click rate, impressions and share watched for past videos | To learn what this audience picks | Do not claim a shape works here |

When the title the person wants and the content of the video disagree, show the exact line of the video that conflicts and ask which one changes.

## Pick the case first

| Case | What changes |
|---|---|
| New video, not yet made | Write the package before the script. If no strong pair can be written, the idea needs work |
| Finished video | Take the promise from what is there, and the picture from real frames |
| Live video with weak clicks | Go to "Repairing a live video" |
| Series | The difference goes first and the series name last, or on the picture only |
| Company or product video | Lead with the viewer's problem. The product name goes first only when people search for it |
| Interview | Lead with the one surprising thing the guest says. The guest's name goes first only if this audience knows it |
| Short or Reel | See the section on Shorts below |

## Step 1. Write the promise
Finish this sentence before writing any title. "After this video, [viewer] will [do, know or decide something] without [the thing they fear or dislike]."

Then collect the raw material from the video itself.

- [ ] The result, in the fewest words.
- [ ] The most surprising true sentence in the transcript.
- [ ] The most specific number, name or time in it.
- [ ] The mistake it corrects.
- [ ] The object, face or screen that shows it best.
- [ ] The words the viewer would type or say, and not the words of the trade.

## Step 2. Decide where the views come from

| Source | The title must | The thumbnail must |
|---|---|---|
| Search | Hold the words people type, near the front | Confirm the topic at a glance |
| Home feed and suggested | Open a question worth a click | Carry the feeling and the stakes |

Most videos lean one way. Say which, and write for it.

| Lean to search when | Lean to the feed when |
|---|---|
| Someone would type the question today and next year | Nobody knows to look for it |
| It is a how to, a fix, a setting or a named product | It is a story, a test, an opinion or a surprise |
| The channel is small and has few regular viewers | The channel has viewers who come back |

## Step 3. Ten titles
- The promise sits in the first 40 characters, because viewers may see only part of a title. Most good titles end before 60. YouTube allows 100, so 40 and 60 are guides and not platform rules. A longer title stays when every word earns its place and the start works alone.
- A number, a name or a date beats an adjective.
- One idea. If it needs "and", it is two videos.
- At most two words in capitals, and no row of symbols.
- Say it the way the viewer would say it to a friend, with no colon in it.

Write about ten titles in as many of these shapes as the video can honestly fill, then keep the best three. Fewer is fine when the rest would be rewordings.

| Shape | Example |
|---|---|
| How to with a result | How to stop a squeaky disc brake in 5 minutes |
| Question the viewer has | Why do my bike brakes squeal when it rains? |
| Mistake | The brake cleaning mistake that makes the squeal worse |
| Number or list | 3 causes of brake squeal and the fix for each |
| Test or comparison | Rubbing alcohol or brake cleaner, which stops the squeal? |
| Story with a result | I fixed 40 squeaky brakes, here is what worked |

A story title needs a true story. If nobody fixed 40 brakes, that title is not offered.

More shapes, when each one works, how each one fails and a way to sharpen a flat title word by word are in `references/titles-and-thumbnails.md`.

Check the ten with the script before choosing. It needs Python 3 and nothing else.

```
python scripts/check_titles.py titles.txt --search "squeaky disc brake"
```

The file holds one title a line. The script prints each title's length and its first 40 characters, fails a title over 60 characters, with more than two words in capitals or with a row of symbols, notes a title joined by "and", and with `--search` says whether the search words are there and inside the first 40. A sample to try is `assets/sample-titles.txt`.

A pass means the title is tidy, not that it is good. A fail for length alone is a hint. Look at what the extra words do, then cut them or keep the title and say why. Choose the three by these tests, in this order.

1. **True.** Point to the second in the video that delivers it.
2. **Specific.** It would be wrong on any other video.
3. **Wanted.** Name the person who would stop for it and why today.
4. **Clear when cut.** Read the first 40 characters alone.
5. **New here.** It does not open like the last ten.

Show the top three with character counts, the shape of each and one line on why it made the cut.

## Step 4. Three thumbnails
Give three concepts that differ in idea and not only in colour. One shows the result, one shows the problem or the tension, one shows the object or the choice. For each, fill this brief so a designer or an image tool can make it.

| Part | Rule |
|---|---|
| Words | Three or four at most, in different words from the title. Many strong thumbnails have none |
| Subject | One thing the eye lands on first, large |
| Feeling | What the viewer should feel, shown by a face, a contrast or a result |
| Layout | Where the subject and the words sit. Keep the bottom right corner clear, because the time stamp covers it |
| Colours | Two or three, with strong contrast between subject and background |
| Small size test | Still readable at the width of a thumb on a phone |
| Real frame | The time in the video it comes from, or the photo to take |
| Leave out | What must not be in the picture, such as a second logo or a busy shelf |

How to shoot the photo, build the layers, test it small and write a prompt for an image tool is in `references/titles-and-thumbnails.md`.

## Step 5. The pairing check
Read each title with each thumbnail and fill the table.

| Check | Pass when |
|---|---|
| One promise | Together they make one promise, not two |
| No repeat | The thumbnail does not repeat the title's words |
| Curiosity | One of them opens a question and the other grounds it |
| Kept | The video delivers it inside the first 30 seconds or says when it will |
| Honest | No fake faces of shock, no circles and arrows at nothing, no result the video does not show |

Three titles and three pictures make nine pairs. Drop any that fails kept or honest, then choose the one you would click as this viewer and give the reason in a sentence. When two are close, prefer the one where the picture and the title each make less sense alone.

Then read the opening of the script. The first spoken line and the first frame should look like the answer to this pair. If they do not, send the pair and the opening to `video-hook-writer` together.

## Step 6. Test plan
Recommend one pairing and one challenger. If the channel can use YouTube's own title and thumbnail test, run the two there and let it finish. It takes up to three versions, runs from Studio on a computer, does not cover Shorts and picks the winner by watch time ([help page](https://support.google.com/youtube/answer/16391400), read 26 December 2026). If not, publish the first choice, note impressions and click rate after the first days, and swap only one element at a time. Judge against the channel's own usual numbers and not against a figure from a blog.

- [ ] The two versions differ in idea. Two shades of one picture teach nothing.
- [ ] The number to watch is written down before the test. Click rate alone can be won by a misleading package, so read share watched beside it.
- [ ] A change by hand compares the same number of days, and the note says what else happened in them.
- [ ] A small number of impressions decides nothing. Wait until the video has at least the channel's usual count for that age.
- [ ] The result goes into a list the channel keeps, with both pictures, so the next package starts from it.

## Repairing a live video

| What the numbers show | Do this |
|---|---|
| Click rate under the channel's usual, share watched at or above it | New package. Change the thumbnail first |
| Click rate fine, early drop in retention | Lower the promise so it matches the video, or show the promised thing in the picture as it really appears |
| Both under the usual | Leave it. Put the time in the next video |
| Few impressions, search video | Check that the title holds the words people type, then see `youtube-video-seo` |
| Steady views from search | Do not touch the title words that bring them. Change only the picture |
| Click rate falls while impressions climb | Normal when strangers begin to see it. Wait |

Start with old videos that still hold viewers well. Change one, wait, and only then do the next.

## Shorts and Reels
The feed shows little or no thumbnail, so the first frame does that job. Give a cover text of 2 to 5 words for the profile grid and a title that holds the search words.

- [ ] The first frame shows the subject in action, sharp and well lit.
- [ ] The cover text sits in the middle, clear of the grid's crop.
- [ ] The title is short enough to read over a moving picture, and does not give away the ending.
- [ ] Covers in one series share a place for the words, so the grid reads as a set.

## Ask only when the answer changes the work
1. Is the number or the result true, and can it be shown? Leave it out until confirmed.
2. May the person in the picture be used, and do they like the frame? Use the object until they agree.
3. Is there a brand rule for thumbnails? Follow the last ten if there is none.

## Output
Titles, briefs and the pairing check are tables, because people compare them side by side. Notes are short bullets.

1. The promise in one sentence and the source the package is written for.
2. Ten titles with the checker's result.
3. The top three with counts, shape and reason.
4. Three thumbnail briefs.
5. The pairing table.
6. The recommended pair with a challenger.
7. The test plan with the number to watch and the date.
8. Not checked, and what to send.

A full package with the script's output is in `references/package-example.md`.

## Done when
- [ ] The recommended title can be traced to a second in the video.
- [ ] The top three pass the checker, or the reason for a long one is given, and they differ in shape.
- [ ] The three concepts have three different subjects.
- [ ] The picture was looked at small, or its brief says it still must be.
- [ ] The pair passes all five pairing checks.
- [ ] Every line of the tick list in `references/titles-and-thumbnails.md` is ticked or does not apply.
- [ ] There is a challenger and a date to look at the result.

## Works well with
Use `video-hook-writer` so the first seconds keep the promise, `youtube-video-seo` for the description and chapters, and `video-retention-review` when clicks are good and watch time is not. Pass on the promise sentence and the chosen pair.
