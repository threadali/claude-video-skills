---
name: ai-video-prompts
description: Write prompts for AI video generators that come out usable on the first tries. Turns a script or storyboard into one prompt a shot, each with subject, action, setting, framing, camera move, light, style and length, keeps a character and look consistent across shots and counts the cost before anything is generated. Use when asked for AI video prompts, text to video prompts, image to video prompts, prompts for Veo, Sora, Runway, Kling, Luma or Pika, b-roll prompts, a faceless video made with AI, or to fix generated clips that look wrong, change the character or ignore the prompt. Not for animated diagrams and text (use animated-explainer-video).
metadata:
  version: 1.0.0
---

# AI video prompts

A video model gives back what the words describe and guesses the rest. This skill writes prompts that leave little to guess, one shot at a time, and plans the shots so the clips cut together.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Nothing is generated until the person approves the cap and the shot list.** A draft take costs money as well.
- **Tool facts are looked up.** Clip length, sizes, price, reference image support, sound and licence terms change often. Read the tool's own page, write the date, or mark the item not checked.
- **No real person's face or voice** without their written consent, and nobody's likeness by description either. "Looks like" a famous person is the same thing.
- **No brand's logo or character** that is not the client's own.
- **Do not prompt "in the style of"** a named living artist or a named film. Describe light, lens, colour and material.
- **A generated picture never stands in as proof.** A result, a testimonial, a product's look or a before and after must be real.
- **Label it.** Generated footage that could be taken for real events is labelled as generated, on screen or in the description, and the platform's own label for altered or synthetic content is switched on where it applies.
- **Children, disasters, news and politics** are left to a person to decide, before any prompt is written.

## What you need first

| Item | What it decides | When it is missing |
|---|---|---|
| The script or storyboard | The shots | Ask for one, or write a shot list and have it approved first |
| The aspect and length | Settings and number of shots | Vertical for a short, wide for a long video, said as an assumption |
| The tool and the plan the person has | Clip length, inputs, price | Write the prompts in plain sentences that work in most tools, and leave the settings line open |
| A spending cap | How many takes | Ask. There is no default for someone else's money |
| Photos of the real product, place or character | Whether shots can start from a picture | Plan around them. A product is never invented |
| The look | The style card | Suggest one and mark it as a suggestion |

Do not rely on memory for a tool's current clip length, aspect options and price.

## Pick the case first

| Case | What changes |
|---|---|
| Faceless video with a voice | Shots illustrate, so vary them. Text and numbers are added in the edit |
| B-roll for a real video | Match the light, colour and lens of the real footage. Keep the shots short |
| A character through many shots | Make the still of the character first. Every shot starts from it |
| A real product | Start from a real photo, keep movement small, and compare every frame with the photo |
| One still brought to life | Prompt only the movement. The picture already holds the rest |
| Fixing clips that came out wrong | Go to "When a clip comes back wrong" with the prompt and the clip side by side |
| Something that was better filmed | Say so. Hands, food, faces with emotion and real places are often cheaper and better with a phone |

## Step 1. Decide what should be generated at all
Go through the board row by row.

| The shot is | Do this |
|---|---|
| Proof, a customer, a result, the product in use | Film it |
| A diagram, a screen, text or a chart | Build it with `animated-explainer-video` or record the screen |
| A place, a mood, weather, something abstract | Good for generating |
| Impossible or too dangerous to film | Good for generating, with a label if it could be taken as real |
| Something in a stock library for less | Use stock, with its licence |
| A person who speaks to camera | Film a person, or keep the speaker off screen |

## Step 2. One shot, one prompt
A model handles one clear action in one place. Split the video into shots of the length the tool makes, often 4 to 10 seconds, and write one prompt for each. Never ask one prompt for a cut, a scene change or two actions in a row.

- [ ] Count the verbs in the action. A fault is more than one main verb. Split the shot.
- [ ] The action can finish inside the clip. A fault when it needs longer than the tool gives. Show only the end of it.
- [ ] Plan a second more at each end than the edit needs, since the first and last moments are often the weakest.

## Step 3. Write the cards
Write a character card, a setting card and a style card once, then paste the same words into every prompt. Changing a word changes the face. Good and weak cards side by side are in `references/prompt-craft.md`.

## Step 4. Write the prompt
Write the fields in this order as plain sentences. The template and a worked example are in `references/prompt-template.md`.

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

Then read each one against this list.

- [ ] **Only things that can be seen.** "Success", "innovative" and "she remembers her childhood" give the model nothing. Write what a camera would catch.
- [ ] **No contradictions.** Close shot with a full view of the street. Night with bright sun. Locked camera with a slow push. Remove one.
- [ ] **Movement has a speed and an end.** "Slowly, then rests" and not only "moves".
- [ ] **Camera and subject movement are told apart.** "The camera stays still while she walks to the left."
- [ ] **What you do not want is not in the main text.** Naming a thing can bring it in. Runway, for one, says "no" phrasing is not supported in its Gen-4 model and may do the opposite ([its guide](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide)). Say what is there instead, such as "an empty street", or use the leave out field when the tool has one.
- [ ] **No text, logo or number** is asked for.
- [ ] **Card words are identical** to the card, copied and not typed again.

## Step 5. Keep the shots consistent
- Where the tool takes a reference image, make one good still of the character and the setting first and start every shot from it. The still fixes the look, so the prompt can deal with the movement.
- Keep the light and the time of day the same within a scene.
- Plan cuts on action or on a change of framing. Two shots with the same framing rarely match well enough to cut between.
- Reuse the seed when the tool offers one and a take was close.
- Where the tool takes an end picture as well, use the last frame of one clip as the first frame of the next for a movement that has to continue.

Weak spots to plan around, so retries are saved.

| Weak spot | What to do |
|---|---|
| Readable text, logos and numbers | Leave them out of the prompt and add them in the edit |
| Hands doing fine work | Frame wider, shorten the shot or cut away |
| Several people interacting | One or two subjects a shot |
| Exact products | Start from a real photo of the product |
| Long continuous action | Break it into shots |
| Speech matched to lips | Use a tool made for it, or keep the speaker off screen |

These are common weak spots and not laws. Models improve, so try the hardest shot once at draft quality before planning around it.

## Step 6. Count the cost before generating
List the shots, the takes you expect for each and the price of a take. Give the total and compare it with the cap. Generate at the cheapest draft setting first, pick the keepers, and only then run the final quality. Nothing is generated until the person approves the cap and the shot list.

| Likely retries | Plan this many draft takes |
|---|---|
| Low, such as a place with a slow push | 2 |
| Medium, such as one person with one simple action | 3 to 4 |
| High, such as hands, animals, water, crowds or a product turning | 5 or more, or change the shot |

Run the shots in this order. The hardest one first, because if it fails the plan changes. Then the shot that sets the look. Then the rest. Stop and ask when half the cap is gone and less than half the shots are chosen.

## Step 7. Judge every take
Watch each clip once at normal speed, once frame by frame and once on a phone. The list of faults to look for, with the fix for each, is in `references/prompt-craft.md`. Log what you tried.

| Shot | Take | Changed from the last | Verdict | Fault | Next |
|---|---|---|---|---|---|

Use the good part. A clip of 6 seconds with 2 clean seconds is enough for many cuts.

## When a clip comes back wrong
Change one field at a time and say which. If the subject drifts, tighten the character card. If the action is wrong, make it one simpler action. If the look drifts, check that the style words are identical. After three failed takes of one shot, change the shot and not the prompt.

| What came back | Change this first | Then |
|---|---|---|
| The prompt was ignored in part | Shorten it. Put the ignored part first | Split into two shots |
| Nothing moves | Name the movement, its speed and its end | Start from a still that is mid action |
| Everything moves | Say the camera is locked and what stays still | Fewer things in the setting |
| Movement is too fast or floats | Ask for less movement in the same time | Slow or speed it a little in the edit |
| Face or clothes change halfway | Shorter clip, start from the still | Turn the person away or go wider |
| Looks plastic | Add material, wear and one light source. Remove words such as "perfect", "ultra" and "8K" | A light grain in the edit |
| Two clips do not match | Same card, same light, start from one still | Put a different shot between them |
| Refused by the tool | Read which rule it names. Do not look for a way around it | Change the shot |

## Output
1. What was assumed, and which tool facts were looked up, with the date.
2. The shots that should be filmed, recorded or bought and not generated.
3. The character card, setting card and style card.
4. A table with one row for each shot showing its number, length, prompt and leave out list.
5. The cost count against the cap, and the order to run them in.
6. The assembly notes that say which shots cut together and where text is added.
7. The list of shots most likely to need retries, each with a fallback.
8. The labels needed, and the approval question.

## Done when
- [ ] No prompt holds two main actions, a contradiction or text to be drawn.
- [ ] Card words match in every prompt.
- [ ] Every shot has a fallback that costs less.
- [ ] The total is under the cap, or the person was told by how much it is over.
- [ ] Nothing generated is used as proof.
- [ ] Rights and labels are answered for each shot, and the tool's terms allow this use on this plan.
- [ ] The person approved the list before the first take.

## Works well with
Take the frames from `video-storyboard` and the look from `video-creative-director`. Add text and diagrams with `animated-explainer-video`, sound with `voiceover-and-sound`, and run `video-pre-publish-check` before posting.
