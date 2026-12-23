---
name: animated-explainer-video
description: Plan and build an animated explainer video from a script. Picks the cheapest way to make it, breaks the script into scenes where one thing moves for one reason, sets the motion and reading time rules, locks the style and gives a build plan with a test still for each scene before the full render. Use when asked for an animated explainer, an explainer video, motion graphics, a 2D animation, a product explainer, a whiteboard or kinetic text video, an animated video made with code such as Remotion or HTML and CSS, or an animation that feels cluttered or too fast. Not for live action or generated footage (use ai-video-prompts).
metadata:
  version: 1.0.0
---

# Animated explainer video

In a good explainer the motion does the explaining. Something appears, connects, changes or is counted, and the viewer understands without being told twice. This skill plans the video so every movement has a job.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What you need first
The approved script with times, the aspect and length, the brand colours and fonts, and whether there is a voice. With no approved script, stop and get one. Animation is the costly step, so it comes after the words are settled.

## Pick the way to build it
Choose the simplest route that can show the idea. Say which you chose and why.

| Route | Good for | Watch out for |
|---|---|---|
| Slides with motion, exported as video | Text, simple diagrams, tight deadlines | Limited easing and timing control |
| An editor with templates | Kinetic text, callouts over footage or screen recordings | Template look, hand work on every change |
| Code rendered, such as HTML and CSS or React frames | Data, diagrams, many versions, exact brand styling | Needs a developer or an agent, and a render step |
| Generated shots | Mood, scenery and things that cannot be drawn quickly | Text and exact detail come out wrong, so add them in the edit |

## One idea a scene
Break the script into scenes. Each scene makes one point and has one main movement.

| Scene | Time | Point | What moves | Why it moves | On-screen text | Voice |
|---|---|---|---|---|---|---|

If the "why it moves" cell is empty, the movement is decoration. Remove it or give it a job.

## Movements that explain

| Movement | Says |
|---|---|
| Appear | This is new, look here |
| Connect | These two things are related |
| Transform | This becomes that |
| Compare | These differ, side by side |
| Count or grow | This is how much |
| Highlight | This part matters now |
| Leave | This is done, forget it |

## Motion rules
- One thing moves at a time. If two things must move, one leads and the other follows a beat later.
- Things ease in and out. Nothing starts or stops at full speed, and nothing bounces unless the brand is playful.
- Most moves take 0.2 to 0.6 seconds. Slower reads as heavy, faster is missed.
- Text holds still long enough to read. Give it 1 second plus a third of a second for every word, and never move text while it is being read.
- No more than 7 words on screen at once in a short and 12 in a long video.
- Something changes at least every 2 to 4 seconds in a short and every 5 to 8 in a long video.
- The same kind of thing always moves the same way. A step always slides in from the same side.
- Keep the same transition between scenes, with one special transition saved for the main payoff.

## Lock the style before building
Four colours for background, ink, muted and accent. Two fonts at most. One drawing style, with the same line weight and corner shape everywhere. If there is a character, one sheet that shows it from the front and the side. Text contrast is at least 4.5 to 1. Write these down as a style card and reuse it in every scene.

## Numbers and charts
A number on screen has a source, shown small in the same scene. A chart with no real data is marked "Illustrative". Count up animations end on the exact figure.

## Building with code
- Fix the size and frame rate first. `1080x1920` for vertical or `1920x1080` for wide, at 30 frames a second.
- Drive every movement from the frame number, so the same frame always renders the same picture.
- Load fonts and images from local files. Nothing is fetched from the network during a render.
- Keep text inside the safe area, about 220 pixels clear at the top and 420 at the bottom of a vertical frame.
- Use the versions already in the project. Do not upgrade a render tool in the middle of a job.

## Test stills first, then render
Render one still for each scene at its busiest moment and show them together. Get a yes on the stills before the full render. Then render one scene, check the timing against the voice, and only then render the whole video. Say how long the full render will take before starting it.

## Sound comes last
Build to the voice timing when there is a voice. Add music and effects after the picture is approved. The video must make sense with the sound off.

## Output
The chosen route with the reason, the scene table, the style card, the build steps, the list of stills to approve, the costly scenes named and the open questions. A filled scene plan with its style card is in `references/scene-plan-example.md`.

## Works well with
Take the script from `short-video-scriptwriter` or `youtube-script-writer`, the look from `video-creative-director` and the approved frames from `video-storyboard`. Use `voiceover-and-sound` for the audio and `video-captions` for the captions.
