# Build and check

## Building with code
- Fix the size and frame rate first. `1080x1920` for vertical or `1920x1080` for wide, at 30 frames a second.
- Drive every movement from the frame number, so the same frame always renders the same picture.
- Load fonts and images from local files. Nothing is fetched from the network during a render.
- Keep text inside the safe area, measured on a `1080x1920` frame. For Reels keep about 270 pixels clear at the top, 670 at the bottom and 65 on each side, from [Meta's guide for Reels ads](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) (read 26 December 2026). For other vertical platforms start with about 220 at the top and 420 at the bottom. One file for several platforms takes the Reels figures. Then check the platform.
- Use the versions already in the project. Do not upgrade a render tool in the middle of a job.

**What breaks a code render, and the cure**

| Fault | Cause | Cure |
|---|---|---|
| Things flicker or jump from frame to frame | A timer, the clock or a random number drives the movement | Work out every position from the frame number. Give random values a fixed seed |
| The browser preview is right and the render is wrong | CSS animations or transitions run on real time | Set styles from the frame, not from a running animation |
| The first frames show another font | The font was not ready | Wait for the fonts before the first frame |
| Images appear late | Still loading | Load them all first |
| Text overflows in one language | Fixed box, longer words | Measure the text, or test with the longest version |
| Sound drifts | Picture and sound were cut at different rates | One frame rate, times written in frames |
| Edges look soft | Moves by part of a pixel, or a small picture made large | Whole pixels for text at rest, larger sources |
| Colours differ from the brand | A colour conversion at export | Export a card with the four colours and compare |

The first three rows match the Remotion pages on [flickering](https://www.remotion.dev/docs/flickering) and [fonts](https://www.remotion.dev/docs/fonts), read 26 December 2026. For another tool, check its own pages.

**A build order that saves work**
1. All words, times and colours in one place, apart from the scenes. A new price is then one change.
2. Empty scenes with the right lengths and only the text. Play it with the voice.
3. The objects at their end positions. These are the stills.
4. The main movement of each scene.
5. The small movements, only where something is missing.
6. Sound.

Write times as frames and as seconds in the plan. At 30 frames a second, 0.4 seconds is 12 frames.

**Before a long render.** Render the first second, the last second and the longest scene. Check the free space on the disk. Time the short render and work out the whole from it, so the time you give is measured.

## Building with slides or an editor
- [ ] One master slide or template holds the colours, fonts and margins.
- [ ] Objects that stay keep the same name and place on the next slide, so a morph or a match works.
- [ ] Auto advance times are set for each slide, and none waits for a click.
- [ ] Every template animation that has no reason was taken off.
- [ ] The export was watched. Slide programs and editors can change timing and fonts at export.

## The finished render
Watch it five times, one job each time.

- [ ] **Cold.** Someone who does not know the subject says afterwards what it explained. A fault when they name the topic and not the point. Go back to the scene where they got lost.
- [ ] **Mute.** The idea is there with no voice.
- [ ] **Reading.** Read every text aloud once while it is up. Note each one you did not finish.
- [ ] **Against the voice.** Each marked word and its movement land together, at the start, the middle and the end.
- [ ] **Frame by frame at each cut.** No stray frame, no flash of an empty scene, no object that jumps.

Then these.

- [ ] Length equals the asked length, end card inside.
- [ ] First frame is a picture and not an empty background, since it may become the cover.
- [ ] Every number equals its source, in the final frame of its movement.
- [ ] "Illustrative" and source lines can be read on a phone.
- [ ] Logo is the current file, with clear space.
- [ ] Fonts, icons and music are on the licence list.
- [ ] The project files, the style card and the voice are saved with the video, so it can be changed later.
