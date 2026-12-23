---
name: ai-video-prompts
description: Write prompts for AI video generators that come out usable on the first tries. Turns a script or storyboard into one prompt a shot, each with subject, action, setting, framing, camera move, light, style and length, keeps a character and look consistent across shots and counts the cost before anything is generated. Use when asked for AI video prompts, text to video prompts, image to video prompts, prompts for Veo, Sora, Runway, Kling, Luma or Pika, b-roll prompts, a faceless video made with AI, or to fix generated clips that look wrong, change the character or ignore the prompt. Not for animated diagrams and text (use animated-explainer-video).
metadata:
  version: 1.0.0
---

# AI video prompts

A video model gives back what the words describe and guesses the rest. This skill writes prompts that leave little to guess, one shot at a time, and plans the shots so the clips cut together.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The script or storyboard, the aspect and length, the tool to be used and a spending cap. Tools change fast, so check the tool's current clip length, aspect options and price on its own page before planning. Do not rely on memory for those.

## One shot, one prompt
A model handles one clear action in one place. Split the video into shots of the length the tool makes, often 4 to 10 seconds, and write one prompt for each. Never ask one prompt for a cut, a scene change or two actions in a row.

## The fields of a prompt
Write them in this order as plain sentences. The template and a worked example are in `references/prompt-template.md`.

| Field | What to say |
|---|---|
| Subject | Who or what, with the details that must not change, such as age, clothes, colour and material |
| Action | One action, with how fast and how it ends |
| Setting | Where and when, with two or three concrete details |
| Framing | Wide, medium or close, and the angle |
| Camera | Locked, slow push in, pan, tracking or handheld. One move only |
| Light | Source, direction and mood, such as soft window light from the left |
| Style | Film look, animation style or lens feel, in the same words for every shot |
| Length and aspect | Seconds and shape, set in the tool's settings when it has them |
| Leave out | What must not appear, if the tool takes a negative prompt |

## Keeping shots consistent
- Write a character card and a style card once, then paste the same words into every prompt. Changing a word changes the face.
- Where the tool takes a reference image, make one good still of the character and the setting first and start every shot from it. Image to video gives more control than text alone.
- Keep the light and the time of day the same within a scene.
- Plan cuts on action or on a change of framing. Two shots with the same framing rarely match well enough to cut between.
- Reuse the seed when the tool offers one and a take was close.

## Things video models get wrong
Plan around them and save the retries.

| Weak spot | What to do |
|---|---|
| Readable text, logos and numbers | Leave them out of the prompt and add them in the edit |
| Hands doing fine work | Frame wider, shorten the shot or cut away |
| Several people interacting | One or two subjects a shot |
| Exact products | Start from a real photo of the product |
| Long continuous action | Break it into shots |
| Speech matched to lips | Use a tool made for it, or keep the speaker off screen |

## Count the cost before generating
List the shots, the takes you expect for each and the price of a take. Give the total and compare it with the cap. Generate at the cheapest draft setting first, pick the keepers, and only then run the final quality. Nothing is generated until the person approves the cap and the shot list.

## Rights and honesty
- No real person's face or voice without their written consent. No brand's logo or character that is not the client's own.
- Do not prompt "in the style of" a named living artist or a named film.
- Generated footage that could be taken for real events is labelled as generated, on screen or in the description, and the platform's own label for altered or synthetic content is switched on where it applies.
- A generated picture never stands in as proof. A result, a testimonial or a before and after must be real.

## Output
The character card and style card, a table with one row for each shot showing its number, length, prompt and leave out list, the cost count against the cap, the assembly notes that say which shots cut together and where text is added, and the list of shots most likely to need retries.

## When a clip comes back wrong
Change one field at a time and say which. If the subject drifts, tighten the character card. If the action is wrong, make it one simpler action. If the look drifts, check that the style words are identical. After three failed takes of one shot, change the shot and not the prompt.

## Works well with
Take the frames from `video-storyboard` and the look from `video-creative-director`. Add text and diagrams with `animated-explainer-video`, sound with `voiceover-and-sound`, and run `video-pre-publish-check` before posting.
