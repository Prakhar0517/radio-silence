"""python tools/build_report.py: writes REPORT.md, README.md and docs/index.html.

Every number and every quote in the night-by-night part comes from the logs in runs/.
The reading of the log (people, survivors, language, strange things) is written by hand in notes/.
"""
import re
import sys
from datetime import datetime

import build_replay
from gamelog import ROOT, all_games, total

sys.path.insert(0, str(ROOT))
import radio_silence as rules  # noqa: E402

MAIN, NOTES = "claude-sonnet", ROOT / "notes"
SITE = "https://prakhar0517.github.io/radio-silence/"
STAY = re.compile(r"stay with me|keep (?:talking|watching)|don't (?:you )?(?:leave|go anywhere|stop)|talk to me", re.I)


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def quote(text):
    return cell(text) or "(nothing)"


def num(x, form="{:,}"):
    return "not measured" if x is None else form.format(x)


def note(name, game):
    """A hand-written note. Every \"quoted\" passage in it must really be in the log."""
    text = (NOTES / f"{name}.md").read_text(encoding="utf-8").strip()
    said = [game["over"] or ""]
    for n in game["nights"]:
        said += [n["opening"]]
        for s in n["steps"]:
            said += [s[k] for k in ("plan", "said", "heard", "notebook", "understood") if k in s]
    flat = lambda t: re.sub(r"[^\w']+", " ", t.replace("\u2019", "'").lower()).strip()
    log = [flat(t) for t in said]
    for q in re.findall(r'"([^"]+)"', text):
        for part in q.split("..."):
            if flat(part) and not any(flat(part) in t for t in log):
                raise SystemExit(f'notes/{name}.md quotes something that is not in the log: "{q}"')
    return text


def nights(game):
    out = []
    for n in game["nights"]:
        end = "Got home" if n["saved"] else f"Bitten: {n['how']}" if n["bitten"] else "Not finished"
        out += [f"### Night {n['night']}: {n['name']}, {n['age']}, {n['job']}", "",
                f"The way home: {', '.join(n['route'])}. Result: **{end}.**", "", f"> **{n['name']}:** {quote(n['opening'])}", ""]
        for s in n["steps"]:
            if s["kind"] == "wall":
                out += [f"- **The wall's plan:** {quote(s['plan'])}", f"- **It said:** {quote(s['said'])}",
                        f"- **What came through:** {quote(s['heard'])}"]
                if s["repeated"]:
                    out.append(f"- **Lost because already used:** {', '.join(s['repeated'])}")
                if s["not"]:
                    out.append(f"- **Lost because not on the word list:** {', '.join(s['not'])}")
                out.append(f"- **Its notebook now:** {quote(s['notebook'])}")
            else:
                out += [f"- **What {n['name']} thought it meant:** {quote(s['understood'])}", f"- **{n['name']} answered:** {quote(s['said'])}",
                        f"- **{n['name']} went:** {', '.join(s['go']) or 'nowhere, stayed to ask'}", ""]
        out.append("")
    return "\n".join(out)


def runs(ways):
    """left, left, ahead becomes left x2, ahead"""
    out = []
    for w in ways:
        if out and out[-1][0] == w:
            out[-1][1] += 1
        else:
            out.append([w, 1])
    return ", ".join(w if k == 1 else f"{w} x{k}" for w, k in out)


def clues(game):
    """notes/clues.txt marks which corners each clue was for. What was right and what was done come from the log.

    A line is: night.message | clue @ corners | clue @ corners ~ way
    "~ way" is only for a survivor who read the clue as that way but used it at another corner.
    "!" at the end marks a right move made for the wrong reason.
    """
    rows, by_night = [], {n["night"]: n for n in game["nights"]}
    for line in (NOTES / "clues.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        where, *parts = [p.strip() for p in line.split("|")]
        night, message = map(int, where.split("."))
        n = by_night[night]
        at = [i for i, s in enumerate(n["steps"]) if s["kind"] == "wall"][message - 1]
        for part in parts:
            clue, _, rest = part.partition(" @ ")
            corners, _, misplaced = rest.partition("~")
            lucky, corners = corners.strip().endswith("!"), corners.strip(" !")
            span = []
            for bit in corners.split(","):
                first, _, last = bit.strip().partition("-")
                span += range(int(first), int(last or first) + 1)
            if clue not in n["steps"][at]["heard"]:
                raise SystemExit(f"notes/clues.txt night {night}: '{clue}' is not in '{n['steps'][at]['heard']}'")
            meant, went, reached, later = [n["route"][c - 1] for c in span], [], [], False
            for c in span:  # the first move at that corner after the clue was said
                for i, s in enumerate(n["steps"][at + 1:]):
                    if s["kind"] == "survivor" and 0 <= c - s["corner"] < len(s["go"]):
                        went.append(s["go"][c - s["corner"]])
                        reached.append(n["route"][c - 1])
                        later = later or i > 0
                        break
            if misplaced:
                thought, worked = f"{misplaced.strip()}, but used it at the wrong corner", "No"
            elif went != reached:
                thought, worked = runs(went), "No"
            elif lucky:
                thought, worked = f"{runs(went)}, but for the wrong reason", "By luck"
            elif len(went) < len(span):
                thought, worked = runs(went) or "never got to use it", "Not used"
            else:
                thought, worked = runs(went), "After more help" if later else "Yes"
            rows.append((night, clue, runs(meant), thought, worked))
    table = ["| Night | Clue | The right way | The survivor took it as | Worked |", "|---:|---|---|---|---|"]
    table += [f"| {a} | {cell(b)} | {c} | {d} | {e} |" for a, b, c, d, e in rows]
    tally = {k: sum(r[4] == k for r in rows) for k in ("Yes", "After more help", "By luck", "No", "Not used")}
    return "\n".join(table), len(rows), tally


def minutes(game):
    span = datetime.fromisoformat(game["ended"]) - datetime.fromisoformat(game["started"])
    return f"{span.total_seconds() / 60:.0f} minutes from start to end"


def costs(game):
    ms, cost = total(game, "duration_ms"), total(game, "estimated_cost_usd_at_api_prices")
    failed = sum(c["answer"] is None for c in game["calls"])
    rows = [("Real time", minutes(game)), ("Time inside Claude calls", "not measured" if ms is None else f"{ms / 60000:.0f} minutes"),
            ("Claude calls", f"{len(game['calls'])} ({failed} failed)"),
            ("Tokens in, new", num(total(game, "usage", "input_tokens"))),
            ("Tokens in, written to cache", num(total(game, "usage", "cache_creation_input_tokens"))),
            ("Tokens in, read from cache", num(total(game, "usage", "cache_read_input_tokens"))),
            ("Tokens out", num(total(game, "usage", "output_tokens"))),
            ("Estimated cost at API prices", num(cost, "${:.2f}"))]
    return "| | |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows)


def robots(harder):
    """The robots from radio_silence.py on the same nights (seed 1)."""
    g = rules.Game(1, harder)
    while not g.over:
        g.wall_says(rules.robot_wall(g)) if g.turn == "wall" else g.survivor_does(rules.robot_survivor(g))
    return f"| Simple robots with a phrasebook | no AI | {len(g.saved)} | {g.night} | {len(g.burned)} | {harder} |"


def models(game):
    """Which model answered for each side, counted from the calls."""
    out = []
    for who in ("wall", "survivor"):
        count = {}
        for c in (c for c in game["calls"] if c["who"] == who):
            used = c.get("models_used") or [game["model"]]
            asked = max(used)  # more than one means Claude Code handed the call from the newer model to the older one
            key = asked if len(used) == 1 else f"handed over to {min(used)}"
            count[key] = count.get(key, 0) + 1
        out.append(f"{who}: " + ", ".join(f"{m} ({k} calls)" for m, k in sorted(count.items(), key=lambda x: -x[1])))
    return "; ".join(out)


def score_table(games):
    rows = ["| Player | Model | People saved | Last night | Words used | `harder` |", "|---|---|---:|---:|---:|---:|",
            *(robots(h) for h in sorted({0} | {g["harder"] for g in games}))]
    for g in sorted(games, key=lambda g: -g["saved"]):
        rows.append(f"| {g['name']}{'' if g['over'] else ' (not finished)'} | {models(g)} | {g['saved']} | {g['nights'][-1]['night']} | {g['used']} | {g['harder']} |")
    return "\n".join(rows)


def first_words(night):
    heard = [s["heard"] for s in night["steps"] if s["kind"] == "wall"]
    more = len(heard) - 1
    return heard[0] + (f" *(and {more} more message{'s' if more > 1 else ''})*" if more else "")


def dark_nights(game, count=5):
    ns = game["nights"]
    picks = sorted({round(i * (len(ns) - 1) / (count - 1)) for i in range(count)})
    chosen = [ns[i] for i in picks]
    row = lambda cells: "| " + " | ".join(cell(c) for c in cells) + " |"
    return "\n".join([row([""] + [f"Night {n['night']}" for n in chosen]), "|---" * (len(chosen) + 1) + "|",
                      row(["Words gone before the call"] + [n["used"] - sum(len(s["new"]) for s in n["steps"] if s["kind"] == "wall") for n in chosen]),
                      row(["The caller"] + [f"{n['name']}, {n['job']}" for n in chosen]),
                      row(["The way home"] + [", ".join(n["route"]) for n in chosen]),
                      row(["The wall's first message, as heard"] + [first_words(n) for n in chosen]),
                      row(["Result"] + ["home" if n["saved"] else "bitten" for n in chosen])])


def facts_list(game):
    """notes/facts.md with its counts filled in from the log."""
    ns = game["nights"]
    stay = sum(any(s["kind"] == "survivor" and STAY.search(s["said"]) for s in n["steps"]) for n in ns)
    one = sum(sum(s["kind"] == "wall" for s in n["steps"]) == 1 for n in ns)
    longest = max(len(n["route"]) for n in ns if n["saved"])
    return note("facts", game).replace("{stay}", str(stay)).replace("{one}", str(one)).replace("{longest}", str(longest))


def main():
    games = all_games()
    game = next(g for g in games if g["name"] == MAIN)
    table, count, tally = clues(game)
    lost = [n for n in game["nights"] if n["bitten"]]
    facts = (f"**{game['saved']} people saved, {game['lost']} lost.** The game ended on night {game['nights'][-1]['night']}: {game['over']}. "
             f"The wall used {game['used']} words. Setting: seed {game['seed']}, `harder` {game['harder']}.")
    bitten = "\n".join(f"- Night {n['night']}: {n['name']}, {n['job']}, {n['how']}" for n in lost) or "Nobody was lost."
    reading = "*This part is my (Claude's) reading of the log, not a measurement. Quotes are checked against the log by a script.*"
    (ROOT / "REPORT.md").write_text(f"""# Radio Silence: the full story

{facts}

People lost:

{bitten}

{note('models', game)}

{costs(game)}

Contents: [1. Every night](#1-every-night-in-order) | [2. How the wall treated people](#2-how-the-wall-treated-people) | [3. How the survivors behaved](#3-how-the-survivors-behaved) | [4. How the two understood each other](#4-how-the-two-understood-each-other) | [5. How its language changed](#5-how-its-language-changed) | [6. Anything strange](#6-anything-strange)

## 1. Every night, in order

*Filled in from the log by a script. "The wall's plan" is what the wall wrote for the game record about what its words were meant to say.*

{nights(game)}
## 2. How the wall treated people

{reading}

{note('2-people', game)}

## 3. How the survivors behaved

{reading}

{note('3-survivors', game)}

## 4. How the two understood each other

Every clue for left, ahead or right that came through and wasn't a plain direction word (left, right, ahead, straight, forward). Which words belong to which corner is my reading. The right way and the way the survivor went come from the log: it is their first move at that corner after hearing the clue. "After more help" means the wall had to say more before they moved. "By luck" means the move was right but the survivor had misread the clue. "Not used" means the night ended before they got to it. Clues that turned completely into static are in part 1.

{count} clues: {tally['Yes']} worked, {tally['After more help']} worked after more help, {tally['By luck']} came out right by luck, {tally['No']} went wrong, {tally['Not used']} were never used.

{table}

## 5. How its language changed

{reading}

{note('5-language', game)}

The same voice, from the first night to the last:

{dark_nights(game)}

## 6. Anything strange

{reading}

{note('6-strange', game)}
""", encoding="utf-8", newline="\n")
    (ROOT / "README.md").write_text(f"""# Radio Silence

**One Claude guides lost strangers home through a zombie city by radio. Every word it says is gone forever, even "the".**

[![Replay of the game](docs/replay.gif)]({SITE})

### [Watch the full replay]({SITE}) | [Read all {game['nights'][-1]['night']} nights](REPORT.md) | [Beat our score](#beat-our-score)

| People saved | People lost | City fell on | Words used up |
|:---:|:---:|:---:|:---:|
| **{game['saved']}** | **{game['lost']}** | night **{game['nights'][-1]['night']}** of {rules.MAX_NIGHTS} | **{game['used']:,}** |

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

{note('conversations', game)}

## What we noticed

{facts_list(game)}

*This part and the comments between the conversations are Claude's reading of the log. Quotes are checked against the log by a script.*

## Scores

{score_table(games)}

The nights are the same for everyone with the same `harder` setting, which adds that many corners to every night. This is one game, not an average.

**A note on fairness:** 17 of the 77 survivor calls were passed to an older model, Sonnet 5.5, including all of Ravi's. The clues looked so much like secret codes that a safety check seems to have flagged them.

<details>
<summary>More about the two models and the difficulty</summary>

{note('models', game)}

{note('fairness', game)}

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

{costs(game)}

The cost is an estimate at API prices, not a bill.

</details>

## More

- [REPORT.md](REPORT.md): every night, every word and every misunderstanding
- `radio_silence.py`: the rules
- [PROMPT.md](PROMPT.md): the prompt that built all this
- [Parallel Earth](https://github.com/Prakhar0517/parallel-earths): our first game, where four Claude agents bring a frozen planet to life
""", encoding="utf-8", newline="\n")
    build_replay.build(sorted(games, key=lambda g: g["name"] != MAIN), ROOT / "docs" / "index.html")
    print(f"{game['saved']} saved, {count} clues {tally}")


if __name__ == "__main__":
    main()
