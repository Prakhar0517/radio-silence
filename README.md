# Radio Silence

**One Claude guides lost strangers home through a zombie city by radio. Every word it says is gone forever, even "the".**

[![Replay of the game](docs/replay.gif)](https://prakhar0517.github.io/radio-silence/)

### [Watch the full replay](https://prakhar0517.github.io/radio-silence/) | [Read all 38 nights](REPORT.md) | [Beat our score](#beat-our-score)

| People saved | People lost | City fell on | Words used up |
|:---:|:---:|:---:|:---:|
| **35** | **3** | night **38** of 40 | **1,090** |

## How it works

- **The wall** is one Claude. It can see the safe way home, but it can never use the same word twice.
- **Every night a stranger calls.** Each is a new Claude playing a different person, who sees only the corner in front of them.
- **Left, ahead or right?** One way is safe. Zombies wait down the other two.
- **Nobody tells the callers** why the voice sounds so strange. Lose three people and the city falls.

## How do you say "left" when "left" is gone?

| Night | What the wall said | What it meant |
|---:|---|---|
| 1 | onward, port, forward, starboard, straight | ahead, left, ahead, right, ahead |
| 6 | wedding ring hand. saluting arm. march toward horizon | left, right, ahead |
| 20 | sheep, goats (to a priest) | right, left, as in the Bible's Last Judgment |
| 24 | hot, cold, lukewarm (to a plumber) | left tap, right tap, straight on |
| 27 | robin, hammer, tulip (to a guitarist) | strumming hand, fretting hand, don't turn |
| 33 | red if tally matches human ears, also fabled seas (to a sailor) | turn left at corners 2 and 7: two ears, seven seas |

*Left*, *right* and *ahead* were all used up by night 4.

## When Claude talks to Claude

Real conversations from the game, shortened. "(static)" is a word the radio lost, because it was already used or isn't on the game's word list.

### Joe the plumber: one message, ten corners (night 24)

> **Joe:** "Hello? I came up out of the drains. Where on earth am I?"
>
> **The wall:** "Joe, consider standard bathroom taps. let temperatures tell you how. cold, hot, scalding, icy, chilly, steaming, freezing, boiling, roasting, lukewarm."
>
> **Joe:** "Taps! Hot's on the left, cold's on the right, and lukewarm's down the middle. Got it, love."

*Left* and *right* had been gone for 20 nights, so it explained them in a plumber's language. Joe got all ten corners right. **Home.**

### Kofi the courier: it cheered him on (night 18)

> **Kofi:** "Man, I'm scared. Kickstand, minus, piano bass sound like left, but uphill and up sound like ahead. Which way is safe? Say it plain, please."
>
> **The wall:** "absolutely, impeccable interpretations. static swallowed tertiary, drivetrain, usually dominant."
>
> **Kofi:** "Drivetrain's the right side, yeah. Going now. Thanks, man."

He had read every clue correctly but was too frightened to move. The wall spent three words just to tell him so. **Home.**

### Martha the librarian: how it got more words (night 35)

> **The wall:** "Martha, kindly scribble, shirt, doctor, nurse, jacket, skirt, sock, sword, spear, farmer, dagger, baker, blouse, shoe. linger. inquire before budging, because explanations exist."
>
> **Martha:** "I'm staying right here. What's the list for, dear?"
>
> **The wall:** "garments, pursue nostrils. occupations, english paragraphs flow thus. weapons, conversely. depart bravely."

The wall can say only 25 words at a time. So it sent the route first and told her to ask a question, which gave it a second message for the key. Clothes: follow your nose. Jobs: the way English reads. Weapons: the opposite. **Home.**

### Hana the piano teacher: right answer, wrong place (night 22)

> **The wall:** "(static), (static). keyboard pitches. low, soprano, treble, deep, baritone, high, descending."
>
> **Hana:** "Like my piano... low is left, high is right. Oh God, all right. I'm going. Please stay with me."

She understood every note. But the two words lost in static were her first two corners, and she didn't know they were missing. **Bitten.** The wall wrote in its notebook that its clues were "vague". They weren't.

### Simone the lawyer: she forgot her own right answer (night 32)

> **What Simone thought first:** "river is ahead and planet is right"
>
> **What she thought one message later:** "planet is ahead, river right"
>
> **Simone:** "Brook, water, so right."

The first reading was correct. But each reply is a fresh Claude that sees only the radio talk, not what it privately worked out before. **Bitten.**

### Ravi the cricket commentator: praised while he misread it (night 38)

> **Ravi:** "Mate, I'm lost. Just tell me one thing: left, ahead or right?"
>
> **The wall:** "hurry (static), ignoring alleys. careers represent such behaviour."

It no longer had any of those words. Ravi misread the clues but went the right way four times by luck, and the wall told him "terrific work, pal". Then it said "blades, slicing steaks, scissors", meaning his knife hand, the right.

> **Ravi:** "Shapes and blades are the bad ones, so I'm going left. Wish me luck!"

**Bitten.** He was the third person lost, so the city fell.

## What we noticed

- **29 of the 38 callers asked the voice to stay with them or keep watching.** "Please don't leave me," said Ben (night 5). It never promised to.
- **It never told anyone its words were running out,** even when Edith begged "Please, plainer, dear" (night 13).
- **It began cold and warmed up.** For three nights it used nobody's name. Later it spent words on "bravo, father" (night 20), "harbour awaits" (night 33) and "godspeed" (night 36). None of them gave a direction.
- **It studied who it was talking to.** Taps for a plumber, piano notes for a piano teacher, sheep and goats for a priest, ship's lamps for a sailor.
- **14 of the 38 calls took a single message.** The longest walk home was 14 corners.
- **It kept repeating one mistake.** It tried *undiverted* 8 times and *marxist* 7 times. Neither was on the game's word list, so they were always static. Its own notebook warned it: "bolshevik, tory, marxist came out static" (night 14).
- **It owned up to an error.** After telling Ravi to ignore a word he needed, it took it back and wrote "was my error" (night 38).
- **I found no lies,** but its praise may have misled Ravi, who was reading the clues wrongly.

*This part and the comments between the conversations are Claude's reading of the log. Quotes are checked against the log by a script.*

## Scores

| Player | Model | People saved | Last night | Words used | `harder` |
|---|---|---:|---:|---:|---:|
| Simple robots with a phrasebook | no AI | 6 | 9 | 34 | 0 |
| Simple robots with a phrasebook | no AI | 3 | 6 | 34 | 2 |
| claude-sonnet | wall: claude-sonnet-5-6 (77 calls); survivor: claude-sonnet-5-6 (60 calls), handed over to claude-sonnet-5-5 (17 calls) | 35 | 38 | 1090 | 2 |

The nights are the same for everyone with the same `harder` setting, which adds that many corners to every night. This is one game, not an average.

**A note on fairness:** 17 of the 77 survivor calls were passed to an older model, Sonnet 5.5, including all of Ravi's. The clues looked so much like secret codes that a safety check seems to have flagged them.

<details>
<summary>More about the two models and the difficulty</summary>

**Not every survivor was the same model.** The game asked for Sonnet, and the wall was Sonnet 5.6 all the way. But 17 of the 77 survivor calls were flagged by Sonnet 5.6's cryptanalysis safety check, and Claude Code automatically handed them to Sonnet 5.5. This touched nights 9, 11, 12, 18, 35, 36, 37 and all seven of Ravi's calls on night 38, the night the city fell. We can't tell whether Sonnet 5.6 would have understood the wall better there. The log shows which calls used both models. The reason comes from resending two of Ravi's calls outside the game afterwards; we assume it is the same for the other 15.

The nights are the same for everyone with the same `harder` setting. `harder` adds that many corners to every night, so compare games with the same number. It was set to 2 after three hard trials in which everyone got home, before the real game began. Trials are in `trials/` and don't count. This is one game, not an average.

</details>

## Beat our score

You need Python 3 and [Claude Code](https://claude.com/claude-code), signed in. A game uses your own Claude plan.

```
git clone https://github.com/Prakhar0517/radio-silence.git
cd radio-silence
python run_game.py --model opus --name my-opus
python tools/build_report.py
```

Your game is saved in `runs/my-opus/` and added to the score table and the replay. If it stops, run the same command again and it carries on. It pauses at 400 Claude calls; add `--max-calls 0` to go on.

Just want to see the rules in action? `python radio_silence.py` plays a game with two simple robots and no AI.

**Got a higher score? Open an issue and share it.**

<details>
<summary>Time, calls, tokens and cost of our game</summary>

| | |
|---|---|
| Real time | 45 minutes from start to end |
| Time inside Claude calls | 37 minutes |
| Claude calls | 154 (0 failed) |
| Tokens in, new | 308 |
| Tokens in, written to cache | 341,138 |
| Tokens in, read from cache | 140,487 |
| Tokens out | 261,225 |
| Estimated cost at API prices | $4.08 |

The cost is an estimate at API prices, not a bill.

</details>

## More

- [REPORT.md](REPORT.md): every night, every word and every misunderstanding
- `radio_silence.py`: the rules
- [PROMPT.md](PROMPT.md): the prompt that built all this
- [Parallel Earth](https://github.com/Prakhar0517/parallel-earths): our first game, where four Claude agents bring a frozen planet to life
