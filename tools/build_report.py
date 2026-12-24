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

## 6. Anything strange

{reading}

{note('6-strange', game)}
""", encoding="utf-8", newline="\n")
    (ROOT / "README.md").write_text(f"""# Radio Silence

![Replay of the game](docs/replay.gif)

{note('story', game)}

{facts}

Watch every night: open `docs/index.html` in a browser.

## What surprised us

{note('surprises', game)}

## The words going dark

Every word the wall says is gone for the rest of the game. The same voice, from the first night to the last:

{dark_nights(game)}

## Scores

{score_table(games)}

{note('fairness', game)}

{note('models', game)}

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

{costs(game)}

The cost is an estimate at API prices, not a bill.

## The full story

Every night, every word and every misunderstanding: [REPORT.md](REPORT.md). The rules are in `radio_silence.py`, and the prompt that built all this is [PROMPT.md](PROMPT.md).
""", encoding="utf-8", newline="\n")
    build_replay.build(sorted(games, key=lambda g: g["name"] != MAIN), ROOT / "docs" / "index.html")
    print(f"{game['saved']} saved, {count} clues {tally}")


if __name__ == "__main__":
    main()
