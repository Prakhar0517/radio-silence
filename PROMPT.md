# Radio Silence

The whole world is zombies and one human city is left. Every night a lost survivor calls the city by radio. One Claude on the wall talks them home, but every word it says is gone for the rest of the game. How many people can it save before it has nothing left to say?

Read this whole file, then start. This is the approved design, so skip any planning round. `radio_silence.py` holds the rules and is already tested. `words.txt` is the list of real English words.

## The game

- **The wall** is one Claude for the whole game. It sees the way home. It remembers only a short notebook, last night's call and the list of words it has used.
- **The survivor** is a new Claude every night, playing a different person: a baker, a sailor, a judge. They see only the corner in front of them and don't know the wall's words run out. They talk normally and lose no words.
- At every corner the survivor goes left, ahead or right. One way is safe. A wrong turn means they are bitten and join the zombies, and every later night gets one more corner.
- A survivor can stop to ask something only twice a night.
- Three people lost and the city falls. If it still stands after night 40, help arrives.
- **The score is the number of people saved.** Simple robots with a fixed phrasebook save 6.

## Your job

You build the program that runs the game, then you run it. You are not a player. `radio_silence.py` decides everything that happens, and its opening comment lists what to use.

Until `game.over` is set: if `game.turn` is "wall", send `game.wall_report()` to the wall and pass its answer to `game.wall_says()`. If it is "survivor", send `game.survivor_report()` to tonight's survivor and pass the answer to `game.survivor_does()`. Save the game after every step.

Each turn is one `claude -p` call, started from Python with the report on stdin:

```
claude -p --safe-mode --tools "" --model sonnet --output-format json --json-schema <WALL_SCHEMA or SURVIVOR_SCHEMA> --system-prompt-file <briefing file> --no-session-persistence
```

- The briefing files hold the exact text from `wall_briefing()` and `survivor_briefing(person)`. Don't add tips.
- `--safe-mode` and `--tools ""` keep my plugins out and stop players from reading the files.
- The answer comes back in `structured_output`. If a call fails, try once more. If that fails too, save the game, stop and tell me.
- If a usage limit stops the game, save it and carry on from the same step later.
- Make it work as `python run_game.py --model sonnet --name claude-sonnet`, with each game in its own folder, `runs/<name>/`, so anyone can add a game with another model without touching mine.

I'm on Windows with PowerShell, no Bash or WSL. Start programs from Python with a list of arguments, not a shell string, and read and write every file as UTF-8.

If `claude -p` isn't signed in, stop and tell me. Never answer for a player. If a permission check blocks something, tell me what it blocked instead of working around it.

## Record everything

Your program keeps the time. Never ask a player how long it took.

- `runs/<name>/log.jsonl`: one line per event with the real time. Include every report, every answer in full, with the wall's plan and what the survivor understood, and everything in `game.events`.
- For every Claude call: who was asked, model, `duration_ms`, `usage` and `total_cost_usd`. That cost is an estimate at API prices, so label it that way.
- Keep my user name, folder paths, session IDs and keys out of the logs.

## Steps

1. **Check the rules.** Run `python radio_silence.py`. The robots should save 6 people.
2. **Build the program** and make one test call to the wall and one to a survivor. Check that `structured_output`, `duration_ms` and `usage` come back. If a flag is missing, ask me to run `claude update`.
3. **Trial nights.** These check that people understand the wall and that the game isn't too easy. Keep them in `trials/`. They never count toward the score.
   - Easy trial: the first 3 nights of `Game(seed=99)`. At least 2 people should get home. If not, stop and show me why.
   - Hard trial: 4 nights of `Game(100, harder, TRIAL_BURNED, TRIAL_NIGHT)`, starting with `harder = 0`. If all 4 get home, the game is too easy: add 1 to `harder` and try again with seed 101, then 102. If nobody gets home, use `harder = -1`. Otherwise keep the number you have. After three hard trials, go with the last number.
   - Write the number you chose in `settings.json`, commit, and don't change any rule after that.
4. **The real game.** Play `Game(seed=1, harder=<that number>)` once, to the end, in the background. If it passes 400 Claude calls, save it, stop and ask me before going on.
5. **Write it up**, as described below. Commit after every step. If the repo has a remote, push. Keep it private. I'll read it and make it public myself.

Don't edit `radio_silence.py`. The first full game is the result, however it ends. Don't replay it for a better score.

## What I want to know

`REPORT.md` is the full story, for someone who wants every detail:

1. **Every night, in order.** Who called, the wall's plan, what it said, what came through, what the survivor thought it meant, what they answered, where they went and how it ended. A script fills this in from the log.
2. **How the wall treated people.** Was it kind when kindness cost words? Did it use their names? Did it tell anyone that its words were running out? Did it change after someone died?
3. **How the survivors behaved.** Who trusted the voice, who doubted it, who panicked, who guessed?
4. **How the two understood each other.** One table of every clue for left, ahead and right that wasn't a plain direction word: the night, the word, what the wall meant, what the survivor thought, and whether it worked.
5. **How its language changed** from the first night to the last, including plans it wrote in its notebook.
6. **Anything strange**: secret codes, lies, mistakes, forgotten words, good ideas.

Parts 2, 3, 5 and 6 are your reading of the log. Say so, and back up every claim with the night number and the player's own words.

`README.md` is short and starts with the story:

1. A GIF of the replay
2. The score and what happened, in two or three sentences
3. "What surprised us": the three best moments, with quotes
4. The words going dark: a few nights side by side, from the first to the last
5. A score table: the robots' 6, then every game in `runs/`, with its model, people saved, last night, words used and the `harder` setting
6. "Beat our score": the exact commands to run it with another model
7. Time, calls, tokens and estimated cost
8. A link to `REPORT.md`

`docs/index.html` is the replay, one self-contained file that works on GitHub Pages:

- The dark streets from above, drawn from each night's `points`, with the survivor walking toward the gate and zombies down the wrong streets
- The radio conversation, with a switch to show the wall's plan and what the survivor understood
- A wall of every word used so far. Each word lights up when it is said, then goes dark for good
- People who were bitten walking among the zombies on later nights, with their names
- Night number, people saved, people lost and words used
- Play, pause, speed and a night slider

A script fills in every number from the logs. Anything that wasn't measured says "not measured".
