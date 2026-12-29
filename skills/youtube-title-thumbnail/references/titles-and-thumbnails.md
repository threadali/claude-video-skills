# Titles and thumbnails, methods and tick list

The working numbers here are starting values. Change them when your own results point elsewhere.

The examples use a made up bike shop. Numbers in them are illustrative.

## Title shapes, when they work and how they fail

| Shape | Works when | Fails when | Repair |
|---|---|---|---|
| How to with a result | People search for the task | The result is missing, as in "How to clean brakes" | Add what they get, "so they stop squealing" |
| Question the viewer has | The words are exactly theirs | The answer is obvious or nobody asks it | Use a question from the comments |
| Mistake | Many make it and it costs something | It is a trick to make people feel stupid | Name the mistake's effect |
| Number or list | Each item can be used alone | The number is padded | Cut to the strong ones and lower the number |
| Test or comparison | Both sides are really tested | The winner is given away or never named | Name the two things and the job |
| Story with a result | It happened to the speaker | The figure is raised to sound better | Use the true, smaller figure |
| Warning | There is a real risk | It is fear with nothing behind it | Name the thing and the harm plainly |
| Before you buy | The viewer is about to spend | It is an advert | Say who should not buy |
| Limit | "With no tools", "in one evening" | The limit is broken in the video | Remove the limit |
| Plain statement | The fact itself surprises | It is only an opinion | Add the reason |

## Sharpening a flat title
Start from the draft and make one change at a time. Stop when it is specific and still true.

1. "Bike brake maintenance tips". The label, names no result.
2. "How to clean disc brakes". A task, no reason.
3. "How to stop disc brakes squealing". The result the viewer wants.
4. "How to stop a squeaky disc brake in 5 minutes". The time, which the video shows.
5. "Squeaky disc brake? Clean the rotor, not the pads". The surprise. Use it only if the video says so.

Moves that help most.

- **Swap the trade word for the viewer's word.** "Noise" and not "acoustic vibration".
- **Swap the adjective for the fact behind it.** "Cheap" becomes the price, "fast" becomes the time.
- **Move the odd part forward.** What is different about this video goes in the first 40 characters.
- **Remove what the picture says.** If the thumbnail shows the brake, the title can spend its words on the cause.
- **Cut the frame.** "Complete guide to", "everything about", "my thoughts on" and "episode 12" go last or go away.
- **Read it aloud with "Have you seen".** "Have you seen how to stop a squeaky brake with a rag?" sounds like speech. A row of search words does not.

## Titles for search
- Hold the search in the order people type it, and do not force it when the sentence breaks.
- One search a title. A second one goes in the description.
- Look at the results page for that search on the day. Note what the first ten all say, then say what they do not. Write the date.
- A year belongs in the title only when the content depends on it and will be updated.

## Titles for the feed
- Leave out one thing the viewer wants. Say what it is about, hold back what happened.
- The missing piece must be nameable. "What the mechanic found inside" is one. "You will not believe this" is not.
- The title carries the facts and the picture carries the feeling, or the other way round.

## Making the picture

### Choosing the subject
1. Go through the video and save ten stills in which something is happening.
2. Shrink them all to about 160 pixels wide and look at them together.
3. Keep those where you can say what is going on without the title.
4. When none passes, take a photo for the thumbnail. It is quicker than rescuing a video frame.

Stills can be saved with ffmpeg when the file is on hand. Make a folder named stills first. This saves one picture every 10 seconds.

```
ffmpeg -i video.mp4 -vf fps=1/10 stills/%03d.jpg
```

### Taking the photo
- Fill the frame with the subject and leave empty space on one side for words.
- Light from the side, with the background darker or lighter than the subject and further away.
- For a face, take several real reactions to the real object. Eyes to the lens or to the object, never past it.
- For hands, show the moment before contact. It suggests movement.
- For a screen, photograph or crop only the part that matters and rebuild small text larger.
- Take it at the shoot, while the light, the object and the person are there.

### Building it
1. Background, simple and a little out of focus.
2. Subject, cut out only if the edge stays clean. A thin outline or a glow is a repair, not a style.
3. One accent, meaning a colour, a mark or a contrast. Not all three.
4. Words last, and try it without them first.

- Use a heavy, plain font. Thin strokes vanish when small.
- Words sit on a calm area and not across a face or the object.
- An arrow or a circle is used only to point at something small that matters.
- Before and after is split down the middle with the same framing on both sides.
- Export in the shape and size the platform asks for. Look up the current numbers and the size limit.

### The small test
- [ ] Shrink to about 160 pixels wide. Name the subject within a second.
- [ ] Turn it grey. The subject still stands out, so the picture does not depend on colour.
- [ ] Blur it. One shape remains, not five.
- [ ] Put it on a light page and on a dark page. The edges do not melt into either.
- [ ] Cover the lower right corner. Nothing is lost.
- [ ] Place it among eight others from the same search. Yours is not the one you skip.

The first three can be made in one image with ffmpeg.

```
ffmpeg -i thumb.png -filter_complex "[0]scale=160:-2,split=4[a][b][c][d];[b]format=gray,format=rgb24[g];[c]gblur=6[l];[d]negate[n];[a]format=rgb24[x];[l]format=rgb24[y];[n]format=rgb24[z];[x][g][y][z]hstack=4" -frames:v 1 small-test.png
```

It shows the picture small, in grey, blurred and with its light and dark reversed. Open the image and look. The reversed one shows whether the subject is held by contrast or by one bright patch.

### A prompt for an image tool
Give it in this order. Subject and action, where it sits in the frame, distance, background, light, two colours, the empty area for words, what to leave out. Add the words in an editor afterwards, because image tools misspell. Do not generate the product being sold, a customer or a result. Use a real photo for those, and check the platform's label rules for realistic generated pictures.

---

# The tick list
Quote the title or name the part of the picture that fails, and put the repair beside it.

## Title
- [ ] **Kept.** The second in the video that delivers it is written down. Lower the promise when there is none.
- [ ] **Specific.** It would be wrong on another video. Add the thing, the number or the person.
- [ ] **Clear when cut.** The first 40 characters hold the subject and the interest. Move the frame words back.
- [ ] **Length.** No word could go without a loss. Past about 60 characters, try cutting the second half of a pair first.
- [ ] **One idea.** No "and" that joins two promises. Choose one.
- [ ] **The viewer's words.** No internal name, no trade term they would not type. Swap it.
- [ ] **True numbers.** Each is in the video and was supplied. Remove the rest.
- [ ] **Calm.** No capitals shouting, no rows of symbols, no "insane". Use the fact.
- [ ] **Different here.** It does not open with the same three words as the last ten titles. Turn it round.
- [ ] **Not a spoiler.** For a feed video, the ending is not in the title. Hold it back and make sure the video gives it.
- [ ] **Safe.** Nothing accuses a named person or company of something the video does not prove. Hold it for a person to decide.
- [ ] **Spelling and names.** Check brand and product names on the owner's site.

## Picture
- [ ] **One subject.** Point to what the eye meets first. A fault when there are two. Remove or shrink one.
- [ ] **Large enough.** The subject fills a third of the picture or more. Crop in.
- [ ] **Really in the video.** The scene or object appears. Replace the picture when it does not.
- [ ] **Words.** Four at most and not the title's. Try none.
- [ ] **Contrast.** Subject against background works in grey. Change the background first.
- [ ] **Corner clear.** The lower right holds nothing that matters. Shift the layout.
- [ ] **Face is real.** The expression came from the event. Use the object when no such frame exists.
- [ ] **Rights.** Photo, font, logo and faces may be used. Replace what is not confirmed.
- [ ] **Fits the channel.** It belongs beside the last ten and is not a copy of one. Keep the constant and change the subject.
- [ ] **No repair marks.** Halos, stretched text and jagged edges are gone at full size.

## Pair
- [ ] **One story.** Tell it in a sentence using both. A fault when you need two sentences. Change the weaker half.
- [ ] **Neither repeats the other.** Cover each in turn. Something is lost both times.
- [ ] **The opening matches.** The first frame or first line of the video shows the promised thing. Send it to the hook writer when it does not.
- [ ] **The right viewer.** The person it attracts is the person the video serves. A broader package brings clicks that leave.

## Traps
- **Falling in love with a clever title.** If it needs the video to be understood, it does not work before the click.
- **Judging at full size.** Everything looks good on a large screen. Nobody sees it there.
- **Copying the winner in the search results.** The results then hold two of the same, and theirs came first.
- **Changing title and picture together.** Something will happen and you will not know why.
- **Writing the package last.** When no honest title is interesting, the time to find out was before filming.
