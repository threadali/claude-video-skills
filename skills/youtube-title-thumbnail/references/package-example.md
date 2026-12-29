# Title and thumbnail package example

A made up bike shop's 4 minute video shows a squealing disc brake made silent with rubbing alcohol and sandpaper. The viewer is a commuter who fixes their own bike. It is a search video, and the search to win is "squeaky disc brake". The ten titles are the sample file that ships with this skill.

## Ten titles, checked by the script
```
python scripts/check_titles.py assets/sample-titles.txt --search "squeaky disc brake"
```

| # | Title | Length | First 40 characters | Result |
|---|---|---|---|---|
| 1 | How to stop a squeaky disc brake in 5 minutes | 45 | How to stop a squeaky disc brake in 5 mi | ok. Note search words in the first 40 |
| 2 | Why do my bike brakes squeal when it rains? | 43 | Why do my bike brakes squeal when it rai | ok. Note search words missing squeaky disc brake |
| 3 | The brake cleaning mistake that makes the squeal worse | 54 | The brake cleaning mistake that makes th | ok. Note search words missing squeaky disc |
| 4 | 3 causes of disc brake squeal and the fix for each | 50 | 3 causes of disc brake squeal and the fi | ok. Note has and, check it is one idea, search words missing squeaky |
| 5 | Rubbing alcohol or brake cleaner, which stops the squeal? | 57 | Rubbing alcohol or brake cleaner, which  | ok. Note search words missing squeaky disc |
| 6 | Squeaky disc brake? Clean the rotor, not the pads | 49 | Squeaky disc brake? Clean the rotor, not | ok. Note search words in the first 40 |
| 7 | Stop brake squeal with a rag and sandpaper | 42 | Stop brake squeal with a rag and sandpap | ok. Note has and, check it is one idea, search words missing squeaky disc |
| 8 | Everything you need to know about why your bicycle disc brakes are squeaking | 76 | Everything you need to know about why yo | FAIL 16 over 60. Note search words missing squeaky brake |
| 9 | STOP Your Brakes SQUEALING FOREVER!! | 36 | STOP Your Brakes SQUEALING FOREVER!! | FAIL 3 words in capitals, row of symbols. Note search words missing squeaky disc brake |
| 10 | Disc brake squeal fixed at home, no new pads | 44 | Disc brake squeal fixed at home, no new  | ok. Note search words missing squeaky |

```
Titles read 10. FAIL, 2 to fix
```

Title 8 is out because its first 40 characters never reach the subject, and title 9 because it shouts and promises forever. The "I fixed 40 brakes" story shape was not written, since nobody supplied that story.

## The top three
| Title | Characters | Shape | Why it made the cut |
|---|---|---|---|
| How to stop a squeaky disc brake in 5 minutes | 45 | How to with a result | Holds all three search words in the first 40 and gives a time |
| Squeaky disc brake? Clean the rotor, not the pads | 49 | Question the viewer has | Search words first, and the answer is not what people expect |
| Rubbing alcohol or brake cleaner, which stops the squeal? | 57 | Test or comparison | Weak for search, strong for the feed, so it is the challenger |

## Three thumbnail briefs
| Part | A. Silent wheel | B. The dirty rag | C. Two bottles |
|---|---|---|---|
| Words | "Squeal gone" | none | "Which one?" |
| Subject | The brake caliper, close, filling half the frame | A white rag with a black stripe of dirt, held up | Rubbing alcohol and brake cleaner side by side |
| Feeling | Relief | Surprise at how dirty it was | A choice |
| Layout | Caliper left, words top right, bottom right clear | Rag in the centre, rotor soft behind, bottom right clear | Bottles left and right, words above, bottom right clear |
| Colours | Dark workshop, one yellow word | White rag on a dark ground | Two bottle colours on plain grey |
| Small size test | The words and the caliper read at thumb width | The stripe reads, the rotor does not need to | Both labels must be large or it fails |

## Pairing check, title 1 with thumbnail B
| Check | Result |
|---|---|
| One promise | pass, a squeal fixed by cleaning |
| No repeat | pass, the thumbnail has no words |
| Curiosity | pass, the rag asks "that came off my brake?" and the title grounds it |
| Kept | pass, the wipe is at second 20 of the video |
| Honest | pass, the rag is the real one from the shoot |

## Recommended pair and test
Title 1 with thumbnail B. Challenger, title 2 with thumbnail A. Run them in YouTube's own title and thumbnail test if the channel has it. If not, publish the first pair, note impressions and click rate after seven days against the channel's own median, and change one element only.
