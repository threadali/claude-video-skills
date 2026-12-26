# Caption craft

## Where to break a line

| Weak break | Better break | Why |
|---|---|---|
| Wipe the rotor with the / clean rag | Wipe the rotor / with the clean rag | "The" stays with its noun |
| It costs 40 / pounds a month | It costs / 40 pounds a month | A number stays with its unit |
| We asked Maria / Santos about it | We asked / Maria Santos about it | A name stays whole |
| You should not / use oil here | You should / not use oil here, or one line | "Not" sits beside the word it changes |
| She turned it / on and it worked | She turned it on / and it worked | A verb keeps its small word |
| Because it was wet the / brake made a noise | Because it was wet, / the brake made a noise | Break where the voice breathes |

Break in this order of preference. After a full stop, after a comma, before "and", "but" or "because", before "with", "in" or "on". Break inside a phrase only when nothing else fits.

The same rules hold between two captions, and matter more there, because the first half is gone when the second appears. Do not end a caption with the first word of the next sentence.

## Timing against the voice
- Bring a caption in as the first word starts. Slightly early is fine, late is noticed.
- Leave it up for a moment after the last word when there is room, and never across the start of the next sentence.
- Leave a very small gap between two captions, so the eye sees that the text changed. When the gap is short but visible, such as a quarter of a second, close it. It looks like a flicker.
- In a pause over about two seconds, take the caption away. Text that stays makes the viewer read it again.

## Timing against the picture
- When a cut comes near the start or the end of a caption, move the caption to the cut. A caption that changes just before or after a cut is distracting.
- When a caption has to cross a cut, let it stay clearly long on both sides.
- When a new person speaks at the cut, the old caption goes with the old shot.

## Shortening a caption that is too fast
Take out in this order, and stop as soon as it fits. A subtitle may be shorter than the speech and must not say something else.

1. Fillers and false starts.
2. Names used to address someone, such as "you know, Sam".
3. Words said twice for effect.
4. "I think that", "what happens is that", when no doubt is meant.
5. Long phrases with a short twin, such as "in order to" and "to".

Never take out "not", "only", "about", a number, a condition or the word that names who said it. For word by word burned in captions nothing is shortened, since the viewer hears and reads together.

## Sounds and speakers
- Write a sound when it changes the meaning, such as `[brake squeals]` or `[silence]`. Skip the ones the picture shows.
- Name the sound and not the feeling. `[slow piano]` is right and `[sad music]` tells the viewer what to think.
- Mark a new speaker with a dash on a new line, or the name in brackets the first time. Keep one way through the file.
- Mark a voice that is not seen, such as `[on phone]`.

## Finding the kind of drift
Compare the caption and the voice near the start, in the middle and near the end.

| What you find | Likely cause | Fix |
|---|---|---|
| The same gap everywhere | An intro was added or cut | Move the whole file by that amount |
| The gap grows steadily | The file was made at another frame rate or speed | Stretch the times by the ratio, or make the file again from the final audio |
| Right until one point, then a fixed gap | A cut or an insert at that point | Move everything after it |
| Several jumps | An edit after captioning | Make the file again. Repairing by hand takes longer |
| Random, both early and late | Poor automatic timing | Time again from the final audio with the corrected words |

To stretch, take two spoken words far apart. Real distance divided by caption distance gives the ratio. Multiply every time by it, then shift until the first word fits.

## File details that break an upload
- [ ] Plain text in UTF-8. Broken accents mean it was saved in another encoding.
- [ ] A comma before the thousandths in `.srt`, a full stop in `.vtt`. A `.vtt` file starts with the line `WEBVTT`.
- [ ] One empty line between captions and none inside a caption. An empty line inside cuts the caption in half.
- [ ] Numbers run from 1 with no gaps.
- [ ] No styling tags. YouTube reads none in an `.srt`, and other players differ. Test one caption before the whole file.
- [ ] Copy and paste from a word processor can change quotes, dashes and the arrow in the time line. Check the arrow.

## Places a careless pass misses
- The first caption, which often starts at zero over a silent logo.
- The last caption, which stays on through the end card.
- Text on screen that the caption covers for one shot only.
- A song or a radio in the background that the machine wrote down as speech.
- Words the machine invented during silence or music. They look normal and nobody said them.
- A brand that is also a common word, written small in some captions.
- The description and title, where the same misspelled name appears again.
