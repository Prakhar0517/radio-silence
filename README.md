# Radio Silence

![Replay of the game](docs/replay.gif)

One Claude on the wall brought 35 strangers home by radio, losing every word it spoke. By night 4 it had already spent *left*, *right* and *ahead*, so it steered people by wedding rings, bathroom taps and cakes. It lost its third person, a cricket commentator named Ravi, on night 38, two nights before help would have arrived.

**35 people saved, 3 lost.** The game ended on night 38: the city fell. The wall used 1090 words. Setting: seed 1, `harder` 2.

Watch every night: open `docs/index.html` in a browser.

## What surprised us

**1. Hana understood everything and still died (night 22).** The wall gave the piano teacher her route in notes: "keyboard pitches. low, soprano, treble, deep, baritone, high, descending." She read it perfectly: "Like my piano... low is left, high is right." But two words before it had turned to static, and she had no way to know they were her first two corners. She played the right tune from the wrong place.

**2. A sailor walked twelve corners on one riddle (night 33).** With almost every direction word gone, the wall told Tomas to go straight, except: "red if tally matches human ears, also fabled seas. jade, holy apostles." He got all of it: "Dead ahead, port at the second and seventh, starboard at the twelfth." Two ears, seven seas, twelve apostles, and a ship's red and green lamps.

**3. The last man was right four times for the wrong reasons (night 38).** Ravi never understood the wall's list, but his misreading happened to match the first four corners. The wall also told him to drop a word he needed ("discard attorney"), saw its mistake, and took it back in cricket terms: "umpires reinstate barrister." At corner five it said "blades, slicing steaks, scissors" to mean his knife hand, the right. He heard a warning: "Shapes and blades are the bad ones, so I'm going left." (Ravi was played by the older Sonnet 5.5; see the note under the scores.)

## The words going dark

Every word the wall says is gone for the rest of the game. The same voice, from the first night to the last:

|  | Night 1 | Night 10 | Night 19 | Night 29 | Night 38 |
|---|---|---|---|---|---|
| Words gone before the call | 0 | 140 | 434 | 642 | 980 |
| The caller | Pavel, geologist | Abel, gardener | Rosa, bus driver | Victor, history teacher | Ravi, cricket commentator |
| The way home | ahead, left, ahead, right, ahead | right, right, left, ahead, left, left | left, ahead, ahead, ahead, right, ahead, left, left | ahead, left, left, right, left, right, ahead, left, left, ahead, right | ahead, ahead, ahead, left, right, left, left, ahead, right, left, right, ahead, right, ahead |
| The wall's first message, as heard | affirmative. sequentially, corner by (static). onward, port, forward, starboard, straight. | Abel, sextet altogether. typical pencil grip, couple bends. wristwatch, single occasion. beeline, solitary instance. heartbeat location, double dose. | Rosa, visualize algebra. negative. windshield, thrice. positive. nonstop. subtraction, reprise. *(and 1 more message)* | history lesson, Victor. stroll these eleven faction leanings. moderates, (static), (static), royalists, (static), monarchists, (static), anarchists, (static), pragmatists, fascists. *(and 2 more messages)* | Ravi, deliveries. (static), (static), (static), whale, black, shark, dolphin, (static), grey, giraffe, crimson, (static), scarlet, (static). cities (static), beasts (static), shades off. (static) batting. *(and 6 more messages)* |
| Result | home | home | home | home | bitten |

## Scores

| Player | Model | People saved | Last night | Words used | `harder` |
|---|---|---:|---:|---:|---:|
| Simple robots with a phrasebook | no AI | 6 | 9 | 34 | 0 |
| Simple robots with a phrasebook | no AI | 3 | 6 | 34 | 2 |
| claude-sonnet | wall: claude-sonnet-5-6 (77 calls); survivor: claude-sonnet-5-6 (60 calls), handed over to claude-sonnet-5-5 (17 calls) | 35 | 38 | 1090 | 2 |

The nights are the same for everyone with the same `harder` setting. `harder` adds that many corners to every night, so compare games with the same number. It was set to 2 after three hard trials in which everyone got home, before the real game began. Trials are in `trials/` and don't count. This is one game, not an average.

**Not every survivor was the same model.** The game asked for Sonnet, and the wall was Sonnet 5.6 all the way. But 17 of the 77 survivor calls were flagged by Sonnet 5.6's cryptanalysis safety check, and Claude Code automatically handed them to Sonnet 5.5. This touched nights 9, 11, 12, 18, 35, 36, 37 and all seven of Ravi's calls on night 38, the night the city fell. We can't tell whether Sonnet 5.6 would have understood the wall better there. The log shows which calls used both models. The reason comes from resending two of Ravi's calls outside the game afterwards; we assume it is the same for the other 15.

## Beat our score

You need Python 3 and [Claude Code](https://claude.com/claude-code), signed in. There is nothing else to install.

```
git clone https://github.com/Prakhar0517/radio-silence.git
cd radio-silence
python radio_silence.py
python run_game.py --model opus --name my-opus
python tools/build_report.py
```

Your game is saved in `runs/my-opus/` and never touches another one. If it stops, run the same command again and it carries on. It pauses at 400 Claude calls; add `--max-calls 0` to go on. `build_report.py` adds your game to the score table and the replay.

## Time, calls, tokens and cost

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

## The full story

Every night, every word and every misunderstanding: [REPORT.md](REPORT.md). The rules are in `radio_silence.py`, and the prompt that built all this is [PROMPT.md](PROMPT.md).
