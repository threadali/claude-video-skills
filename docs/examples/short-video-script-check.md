# Worked example, checking a short video script

The request was "write a 20 second Reel for a bike shop about fixing a squeaky disc brake, voice on". The two options below are the sample that ships with the skill, in `skills/short-video-scriptwriter/assets/sample-script.md`. Option 2 is a first draft kept on purpose, to show what the checker catches.

## The command

```
python skills/short-video-scriptwriter/scripts/check_script.py skills/short-video-scriptwriter/assets/sample-script.md --length 20
```

## What it printed, unedited

## Option 1

| Beat | Time | Seconds | Spoken words | Words per second | Result |
|---|---|---|---|---|---|
| b1 hook | 0 to 2 | 2 | 6 | 3.0 | ok |
| b2 confirm | 2 to 5 | 3 | 9 | 3.0 | ok |
| b3 payoff | 5 to 11 | 6 | 14 | 2.3 | ok |
| b4 step | 11 to 15 | 4 | 9 | 2.2 | ok |
| b5 close | 15 to 18 | 3 | 8 | 2.7 | ok |
| b6 end card | 18 to 20 | 2 | 0 | 0.0 | ok |

Length 20 s. Spoken words 46. Average pace 2.6 words per second over the spoken beats.
Note. b5 close shows a number, confirm it is an instruction or has a source.
PASS

## Option 2

| Beat | Time | Seconds | Spoken words | Words per second | Result |
|---|---|---|---|---|---|
| b1 hook | 0 to 3 | 3 | 14 | 4.7 | too fast, 14 words need 4.7 s and on-screen text is 9 words, limit 7 and ends at 3 s, a hook must end by 2 s and 14 spoken words, a hook has 6 at most |
| b2 confirm | 3 to 5 | 2 | 13 | 6.5 | too fast, 13 words need 4.3 s |
| b3 payoff | 5 to 12 | 7 | 12 | 1.7 | ok |
| b4 close | 12 to 17 | 5 | 10 | 2.0 | ok |
| b5 end card | 17 to 20 | 3 | 5 | 1.7 | last beat should be an end card with no words and end card is 3 s, it should be 2 s |

Length 20 s. Spoken words 54. Average pace 2.7 words per second over the spoken beats.
FAIL with 7 problem(s)
 - b1 hook too fast, 14 words need 4.7 s
 - b1 hook on-screen text is 9 words, limit 7
 - b1 hook ends at 3 s, a hook must end by 2 s
 - b1 hook 14 spoken words, a hook has 6 at most
 - b2 confirm too fast, 13 words need 4.3 s
 - b5 end card last beat should be an end card with no words
 - b5 end card end card is 3 s, it should be 2 s

2 option(s) checked, 1 passed, 1 failed.

## The same check on captions

```
python skills/video-captions/scripts/check_captions.py skills/video-captions/assets/sample-captions.srt --max-chars 32
```

| Measure | Value |
|---|---|
| Captions read | 7 |
| Last caption ends at | 0:17.9 |
| Time with a caption on screen | 17.5 s |
| Average reading speed | 14.5 characters a second |
| Fastest caption | 60.0 characters a second |
| Limits used | 2 lines, 32 characters a line, 20 characters a second, 0.7 to 7 s |

FAIL with 7 problem(s)

| Caption | At | Problem |
|---|---|---|
| caption 3 | 0:05.0 | line of 72 characters, limit 32 |
| caption 3 | 0:05.0 | 60 characters a second, limit 20. Needs 3.6 s or fewer words |
| caption 4 | 0:06.1 | overlaps the caption before it by 0.10 s |
| caption 5 | 0:11.0 | 35 characters a second, limit 20. Needs 0.7 s or fewer words |
| caption 5 | 0:11.0 | on screen 0.40 s, shortest allowed 0.7 s |
| caption 6 | 0:11.5 | 3 lines, limit 2 |
| caption 8 | 0:15.0 | numbered 8, expected 7 |

## And on YouTube chapters

```
python skills/youtube-video-seo/scripts/check_chapters.py skills/youtube-video-seo/assets/sample-chapters.txt --length 6:10
```

| Starts | Title | Lasts | Result |
|---|---|---|---|
| 0:05 | Intro | 35 s | ok |
| 0:40 | Why disc brakes squeal | 75 s | ok |
| 1:55 | Clean the rotor | 7 s | lasts 7 s, shortest allowed is 10 s |
| 2:02 | Sand the brake pads | 128 s | ok |
| 4:10 | Bed the pads in so the noise stays away for good | 80 s | ok |
| 5:30 | When to replace the pads | 40 s | ok |

Note. 0:05 is titled Intro, a phrase people search for would say more.
Note. 4:10 has a title of 11 words, 6 or fewer reads better.
FAIL with 2 problem(s). YouTube will not show these chapters.
 - the first chapter starts at 0:05, it must start at 0:00
 - 1:55 lasts 7 s, shortest allowed is 10 s
