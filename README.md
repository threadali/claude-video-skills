# Scroll Stopper · Claude Video Skills and Agents for YouTube Shorts, Reels and TikTok

Claude video skills for Claude Code that take a video from idea to upload. You get 18 skills and 7 agents that write the hook and the script, plan the storyboard and the shoot, cut the rough recording, direct an animated explainer, write AI video prompts, prepare the voice over and captions, and do the YouTube SEO. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 18](https://img.shields.io/badge/skills-18-brightgreen.svg)](#the-18-claude-video-skills)
[![Agents 7](https://img.shields.io/badge/agents-7-brightgreen.svg)](#the-video-agent-team)

**Who it is for.** Creators, YouTubers, social media managers, marketers, founders and agencies who want Claude to work on short form video and YouTube the way a careful producer does.

**What you get.**

- A YouTube Shorts script, Reel script or TikTok script in timed rows, with three options and a timing check run by a script
- Video hooks that stop the scroll and keep their promise, six for every idea
- A long form YouTube script built on the BORE formula, with a payoff every 15 to 45 seconds
- A storyboard and a beat sheet you can approve before anything is filmed, animated or rendered
- A filming setup for the room and gear you have, sound first, with a take log and a b-roll list
- A cut list that removes silences, filler words and restarts from a rough recording, with exact times
- A plan for an animated explainer video where every movement has a job
- AI video prompts written one shot at a time, with the cost counted before anything is generated
- A voice over script, a sound cue sheet and captions that pass a reading speed check
- A YouTube title and thumbnail written as one package, with the titles checked by a script, plus the description, chapters and tags
- Shorts cut from a long video or podcast, with exact in and out times
- A retention review and a channel audit that each end in one fix, with the numbers worked out by a script
- No invented statistics, stories or footage, and nothing is ever posted for you

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/claude-video-skills
/plugin install scroll-stopper-video@scroll-stopper-video
```

Then just ask. "Write a 30 second Short about our new menu", "Give me hooks for this Reel" or "Write the YouTube description and chapters for this video". Claude picks the right video skill by itself.

Already use the [360 Marketing marketplace](https://github.com/threadali/claude-marketing-skills)? Then one line is enough.

```
/plugin install scroll-stopper-video@360-marketing
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/claude-video-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r claude-video-skills/skills/* ~/.claude/skills/
cp claude-video-skills/agents/*.md ~/.claude/agents/
```

Nine skills ship a small Python script. Eight need Python 3 and nothing else. The one that measures a finished video also uses ffmpeg, and says so when it is not installed.

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update scroll-stopper-video
/plugin uninstall scroll-stopper-video@scroll-stopper-video
```

</details>

## The 18 Claude video skills

The skills follow the order a video is made in, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Plan] --> B[Write]
  B --> C[Direct]
  C --> D[Shoot and build]
  D --> E[Package]
  E --> F[Review]
  F --> A
```

### Video idea and hook skills

| Skill | Ask it to |
|---|---|
| `video-idea-finder` | Find video ideas worth making and rank them, with a reason on every keep and drop |
| `video-hook-writer` | Write six hooks for one idea, each with the line, the first frame and the text, and name the best two |

### Video script writing skills

| Skill | Ask it to |
|---|---|
| `short-video-scriptwriter` | Write a Shorts, Reels or TikTok script in timed rows, three options, timing checked by a script |
| `youtube-script-writer` | Write a long YouTube script with the BORE formula, outline first, then the full script |

### Storyboard and creative direction skills

| Skill | Ask it to |
|---|---|
| `video-creative-director` | Set the look, the beat sheet and three style options, or break down a reference video |
| `video-storyboard` | Lay the video out frame by frame with an asset list, ready for sign off |

### Filming and video editing skills

| Skill | Ask it to |
|---|---|
| `video-filming-guide` | Set up sound, light and framing for a talking head, demo or screen recording, with a check before you press record |
| `video-edit-cut-list` | Find the silences, filler words, restarts and tangents in a rough recording and list every cut with its times |

### Animated explainer, AI video and sound skills

| Skill | Ask it to |
|---|---|
| `animated-explainer-video` | Plan an animated explainer scene by scene and pick the cheapest way to build it |
| `ai-video-prompts` | Write one prompt a shot for an AI video generator and keep the character consistent |
| `voiceover-and-sound` | Mark up the voice over and write the music and sound effect cue sheet with levels |
| `video-captions` | Write or fix captions and subtitles, and check an SRT file with a script |

### YouTube SEO and packaging skills

| Skill | Ask it to |
|---|---|
| `youtube-title-thumbnail` | Write ten titles, check them with a script, keep three, and brief three thumbnails that pair with them |
| `youtube-video-seo` | Write the description, chapters, tags and hashtags, and check the chapters with a script |
| `long-video-to-shorts` | Find the moments in a long video or podcast that work as Shorts, with exact times |

### Video review and channel audit skills

| Skill | Ask it to |
|---|---|
| `video-pre-publish-check` | Measure a finished video, walk over 100 tick list lines in fifteen areas and say publish, fix first or hold |
| `video-retention-review` | Read a retention graph or CSV against your own channel and name the one change to make |
| `youtube-channel-audit` | Audit a YouTube channel in seven checks, with medians, winners and misses from your export, and bring it down to one fix |

## The video agent team

Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `creative-producer` | A request covers more than one area and you want one plan and one answer |
| `scriptwriter` | You need ideas, hooks, a short script, a YouTube script or clips from a long recording |
| `storyboard-artist` | You need a look, a beat sheet, a storyboard or a reference broken down |
| `video-editor` | You need a filming setup, a shoot sheet or a rough recording cut down |
| `motion-designer` | You need an animated explainer planned or prompts for AI video |
| `voice-and-sound-editor` | You need a voice over, a sound cue sheet, captions or an SRT file |
| `youtube-seo-specialist` | You need a title and thumbnail, a description and chapters, or the numbers read |

## A worked example

One request, "write a 20 second Reel for a bike shop about fixing a squeaky disc brake, voice on". The script below is the first option of the sample that ships with the skill, for a made up shop.

| Beat | Time | Spoken line | On-screen text | Shot keywords |
|---|---|---|---|---|
| b1 hook | 0 to 2 | This brake screamed a minute ago. | Silent now | wheel spinning, brake squeezed, no noise |
| b2 confirm | 2 to 5 | If your disc brake squeals, the pads are dirty. | Dirty pads squeal | finger pointing at caliper |
| b3 payoff | 5 to 11 | Pull the wheel, then wipe the rotor with rubbing alcohol on a clean rag. | Wipe the rotor | wheel out, rag on rotor |
| b4 step | 11 to 15 | Sand the pads lightly until the shine is gone. | Sand off the shine | pad on sandpaper, grey dust |
| b5 close | 15 to 18 | Refit the wheel and brake hard ten times. | Brake hard 10 times | wheel in, rider braking |
| b6 end card | 18 to 20 | none | none | shop logo on plain ground |

Claude then ran the skill's script on it.

```
python skills/short-video-scriptwriter/scripts/check_script.py skills/short-video-scriptwriter/assets/sample-script.md --length 20
```

What it printed for this option, unedited.

| Beat | Time | Seconds | Spoken words | Words per second | Result |
|---|---|---|---|---|---|
| b1 hook | 0 to 2 | 2 | 6 | 3.0 | ok |
| b2 confirm | 2 to 5 | 3 | 9 | 3.0 | ok |
| b3 payoff | 5 to 11 | 6 | 14 | 2.3 | ok |
| b4 step | 11 to 15 | 4 | 9 | 2.2 | ok |
| b5 close | 15 to 18 | 3 | 8 | 2.7 | ok |
| b6 end card | 18 to 20 | 2 | 0 | 0.0 | ok |

```
Length 20 s. Spoken words 46. Average pace 2.6 words per second over the spoken beats.
Note. b5 close shows a number, confirm it is an instruction or has a source.
PASS
```

The sample also holds a second option, a first draft kept on purpose. The script failed it, unedited.

```
FAIL with 7 problem(s)
 - b1 hook too fast, 14 words need 4.7 s
 - b1 hook on-screen text is 9 words, limit 7
 - b1 hook ends at 3 s, a hook must end by 2 s
 - b1 hook 14 spoken words, a hook has 6 at most
 - b2 confirm too fast, 13 words need 4.3 s
 - b5 end card last beat should be an end card with no words
 - b5 end card end card is 3 s, it should be 2 s
```

A script that reads fine on paper can still be impossible to say in the time it has. The first option fits 46 words into 18 seconds of speech. The second asks for 14 words in a 3 second hook, which nobody can say clearly. The full output, with the same kind of check on a caption file and on YouTube chapters, is in [docs/examples/short-video-script-check.md](docs/examples/short-video-script-check.md).

### More worked examples

Every example below is a filled result for the same made up bike shop, so you can see what a skill hands back before you install it. Four of them show a script's output as printed, and all four are collected in [docs/examples/edit-and-analytics-scripts.md](docs/examples/edit-and-analytics-scripts.md).

| You ask for | Example |
|---|---|
| Video ideas ranked, with the drops explained | [idea list](skills/video-idea-finder/references/idea-list-example.md) |
| Six hooks tested, two kept | [hook table](skills/video-hook-writer/references/hook-example.md) |
| A shoot planned for one phone and a window | [shoot sheet](skills/video-filming-guide/references/shoot-sheet-example.md) |
| Dead air and filler cut from a rough recording | [cut list](skills/video-edit-cut-list/references/cut-list-example.md) |
| Voice over markup and a sound cue sheet | [cue sheet](skills/voiceover-and-sound/references/cue-sheet-example.md) |
| A full YouTube script with every beat labelled and timed | [long script](skills/youtube-script-writer/assets/sample-long-script.md) |
| Ten YouTube titles checked and a thumbnail brief | [title and thumbnail package](skills/youtube-title-thumbnail/references/package-example.md) |
| Shorts found in a 24 minute video | [clip sheet](skills/long-video-to-shorts/references/clip-sheet-example.md) |
| A last check before posting | [report with a hold verdict](skills/video-pre-publish-check/references/report-example.md) |
| A retention curve read against the channel | [retention review](skills/video-retention-review/references/review-example.md) |
| A YouTube channel audit from an export | [channel audit](skills/youtube-channel-audit/references/audit-example.md) |

## How it behaves

Every skill restates your brief, works from what you give it, and marks anything it could not check as not checked. A number on screen needs a source, and a missing one is marked `[needs source]`. No story, testimonial or footage is made up. A reference video is studied for its pace and style, and its footage, music and catchphrases are left alone. The script is approved before the storyboard, the storyboard before any render, and a spending cap before any paid generation. Nothing is posted, published or changed on your channel, and no skill asks for a password.

## FAQ

### Can Claude write a YouTube Shorts script?

Yes. Ask "write a 30 second Short about" your topic and `short-video-scriptwriter` gives you three options in timed rows, each with the spoken line, the on-screen text and shot keywords. The hook ends by second 2, the payoff starts by second 15 and a script checks that every line can be said in the time it has.

### How many words is a 30 second video script?

About 70 to 85 spoken words. People speak clearly at 2.5 to 3 words a second, and a short ends on a 2 second end card with no words. A 20 second video holds about 45 to 55 words and a 60 second video about 145 to 170. The script checker counts this for every beat.

### What makes a good hook for a short video?

A good hook makes one promise in the first 2 seconds and the video keeps it. The spoken line, the first frame and the on-screen text all say the same thing. `video-hook-writer` writes six hooks from six families, tests each one and drops any hook the video cannot keep.

### Can Claude make a video?

Claude does the work around the camera. It writes the script, the storyboard, the scene plan, the prompts for an AI video generator, the voice over markup and the captions. With a code rendered route it can also build an animated explainer in your project. Filming, generating and posting stay with you.

### Can Claude do YouTube SEO?

Yes. `youtube-title-thumbnail` writes the title and thumbnail as one package, and `youtube-video-seo` writes the description, chapters, tags and hashtags. It tests them against the three searches you want the video found for, and a script checks that YouTube will show the chapters.

### How do I add chapters to a YouTube video?

Put a list of timestamps in the description. The first must start at `0:00`, there must be at least three, they must be in order and each must last at least 10 seconds. Ask Claude for chapters from your transcript and `youtube-video-seo` writes and checks them.

### Can I use it for a faceless YouTube channel?

Yes. `video-idea-finder` finds topics for the niche, `youtube-script-writer` writes the script, `ai-video-prompts` writes the b-roll prompts one shot at a time and `voiceover-and-sound` marks up the script for a recorded or text to speech voice. You run the voice and video tools yourself and check every clip before it goes out.

### How do I remove silences and filler words from a video?

Export the timed transcript as an `.srt` file and ask Claude to tighten the recording. `video-edit-cut-list` runs a script that lists every silence, every line of pure filler and every restart with its in and out time and the seconds saved. Claude adds the cuts only a reader can find, such as a tangent, and you or your editor make the cuts.

### What do I need to film a talking head video?

A phone, a window and a quiet room with soft furniture are enough to start. `video-filming-guide` puts sound first, then light, then framing, and gives you a check to run before you press record. It works from the gear you already own.

### Why do viewers drop off in the first 30 seconds?

Most often the opening did not confirm what the title and thumbnail promised, or it took too long to start. `video-retention-review` compares the first 30 seconds with your own channel's usual number, finds every cliff after that and ties each one to the line being said.

### How do I turn a long video into Shorts?

Give Claude the transcript with times and ask for the best clips. `long-video-to-shorts` finds the moments that stand on their own, ranks them and gives exact in and out times, a new first line, the crop plan for vertical and a title for each.

### Do I need an API key or a video tool?

No. Every skill works from what you type, paste or attach. The scripts need Python 3, and the one that measures a finished video also uses ffmpeg. If you already use a video generator or an editor, the skills write for it and you run it.

### Does it work outside Claude Code?

The skills are plain folders with a `SKILL.md` file, the open Agent Skills format. Any tool that reads that format can load them. The agents and the plugin install are for Claude Code.

### Is it free?

Yes. The licence is MIT, so you can use it for client work and change it as you like.

## More Claude skills like these

All sets install the same way and work together. The hub that lists them all is [360 Marketing · Claude Skills](https://github.com/threadali/claude-marketing-skills).

| Skill set | What it helps with |
|---|---|
| [Page One](https://github.com/threadali/claude-seo-skills) | SEO audits, keyword research, topical maps and content briefs |
| [Answerable](https://github.com/threadali/claude-aeo) | AEO and getting named in AI answers |
| [SEO Agency Autopilot](https://github.com/threadali/claude-seo-agency) | Running an SEO agency day to day |
| [Click Magnet](https://github.com/threadali/claude-ads-skills) | Google Ads and Meta Ads |
| [Feed Worthy](https://github.com/threadali/claude-social-media) | Social media content |
| [Human Touch](https://github.com/threadali/claude-copywriting) | Copywriting that reads like a person |
| [Converted](https://github.com/threadali/claude-cro) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/claude-tracking-analytics) | Analytics and tracking |
| [Inbox Ready](https://github.com/threadali/claude-email-marketing) | Email marketing |
| [Press Worthy](https://github.com/threadali/claude-digital-pr) | Digital PR and earned coverage |
| [Pipeline Full](https://github.com/threadali/claude-sales-skills) | Sales |
| [Fast Lane](https://github.com/threadali/claude-page-speed) | Web performance and Core Web Vitals |
| [Pixel Perfect](https://github.com/threadali/claude-design-skills) | Design |
| [Ship It](https://github.com/threadali/claude-web-dev) | Web development |
| [Locked Down](https://github.com/threadali/claude-website-security) | Security |

## Why I built this

I run an SEO and marketing agency, and video is now part of almost every client's plan. Most AI video scripts I saw opened with a made up story, ran too long to say aloud and promised things the video never showed. These are the rules my team writes and checks video by, so Claude works the way we do and the output is something you can film.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py`. Every skill keeps five phrases that should pick it and three that should not, and `python scripts/trigger_check.py prompt` turns them into one test you can give to a model.

## Credits

Made by Ali Sheikh. [Website](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
