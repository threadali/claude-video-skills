# Cut list example

A made up bike shop recorded 40 seconds at the bench for a 30 second video. The timed transcript is the sample file that ships with this skill.

## Editorial cuts, found by reading
| Line | Read | Decision |
|---|---|---|
| "Today I want to show you how to stop a disc brake squealing." | Says what the video will do. It is also the only line that names the topic | Keep, and ask for a better hook in the next recording |
| "And then the pads." | Says what comes next and nothing else | Cut the line, the next sentence names the pads anyway |
| "That is the whole fix." | Lands the ending | Keep |

## Mechanical cuts, as the script printed them
```
python scripts/find_cuts.py assets/sample-rough-cut.srt --keep
```

| # | Cut from | Cut to | Saves | Kind | Sure or check | Words |
|---|---|---|---|---|---|---|
| 1 | 0:00.4 | 0:01.6 | 1.2 s | filler | sure | Um, okay so |
| 2 | 0:01.8 | 0:03.8 | 2.0 s | silence | sure | no speech |
| 3 | 0:03.9 | 0:07.1 | 3.2 s | restart | sure | Today I want to show you how to |
| 4 | 0:13.6 | 0:15.7 | 2.1 s | silence | sure | no speech |
| 5 | 0:15.8 | 0:19.1 | listen | filler | check | 2 inside. First, um, pull the wheel out and, you know, put i |
| 6 | 0:22.8 | 0:27.9 | listen | slow | check | And then the pads. |
| 7 | 0:31.8 | 0:33.2 | 1.4 s | silence | sure | no speech |
| 8 | 0:33.4 | 0:34.3 | 0.9 s | filler | sure | Uh |

```
Captions read 11. Recording runs 0:39.6 from first word to last.
Sure cuts 6, saving 11.2 s. Left after sure cuts 0:28.4.
To check by ear 2.

Keep ranges after the sure cuts
1. 0:07.1 to 0:13.6
2. 0:15.7 to 0:31.8
3. 0:34.3 to 0:40.0
```

## The cut list handed to the editor
| # | Cut from | Cut to | Saves | Kind | Why | Cover | Sure or check |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.4 | 0:07.1 | 6.7 s | filler, silence, restart | Three cuts in a row, so the video starts on the second try of the first line | none, it is the start | sure |
| 2 | 0:13.6 | 0:15.7 | 2.1 s | silence | Reaching for the wheel | B-roll of the alcohol, rag and sandpaper on the bench | sure |
| 3 | 0:15.8 | 0:19.1 | listen | filler | "um" and "you know" inside the line | Punch in by 15 percent | check |
| 4 | 0:22.8 | 0:27.9 | 5.1 s | editorial, slow | The line only says what comes next, and it hangs for 5 seconds | Close shot of the pad on sandpaper | sure after reading |
| 5 | 0:31.8 | 0:34.3 | 2.5 s | silence, filler | A pause and an "uh" | Plain jump cut, the frame changes to the wheel going back in | sure |

Running time before `0:39.6`. After the script's sure cuts `0:28.4`. After cut 4 as well, about `0:23.3`. The target is 30 seconds, so nothing more needs to go, and the pauses in the demo can stay.

To check by ear. Cut 3, since the transcript has no time for single words. In cut 4 the script only flagged the line as slow. Reading it made it a cut.

Not judged from text. Whether the hands are doing something worth seeing during the silence at `0:13.6`.

## Reading across the joins
| Join | Reads now as | Result |
|---|---|---|
| After row 2 | "some sandpaper. First, pull the wheel out" | Good, "First" still opens the steps |
| After row 4 | "the rag comes away clean." then the line about sanding | Good, the next sentence names the pads |
| After row 5 | The step before the refit, then the refit | Good, the order of the steps is the same |

No condition was removed. A search of the cut words for "only", "unless", "about" and "not" found none.

## For the person to decide
- The first line still says what the video will do. A better opening is the silent wheel, which has to be filmed. Until then the video starts on this line.
- The silence at `0:13.6` is passed as sure only if nothing useful happens in the picture. Look at it once.
