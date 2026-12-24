"""python tools/build_report.py: writes REPORT.md, README.md and docs/index.html.

Every number and every quote in the night-by-night part comes from the logs in runs/.
The reading of the log (people, survivors, language, strange things) is written by hand in notes/.
"""
import re
from datetime import datetime

import build_replay
from gamelog import ROOT, all_games, total

MAIN, NOTES = "claude-sonnet", ROOT / "notes"
PLAIN = {"left", "right", "ahead", "straight", "forward"}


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


def clues(game):
    """notes/clues.txt marks which corners each clue was for. What was meant and what was done come from the log.

    A line is: night.message | clue @ corner(s) | clue @ corner(s) = way (only if the wall itself meant another way)
    """
    rows, by_night = [], {n["night"]: n for n in game["nights"]}
    for line in (NOTES / "clues.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        where, *parts = [p.strip() for p in line.split("|")]
        night, message = map(int, where.split("."))
        n = by_night[night]
        spots = [i for i, s in enumerate(n["steps"]) if s["kind"] == "wall"]
        wall = n["steps"][spots[message - 1]]
        after = n["steps"][spots[message - 1] + 1] if spots[message - 1] + 1 < len(n["steps"]) else None
        after = after if after and after["kind"] == "survivor" else None
        for part in parts:
            clue, _, rest = part.partition(" @ ")
            corners, _, other = rest.partition("=")
            first, _, last = corners.strip().partition("-")
            span = range(int(first), int(last or first) + 1)
            if clue not in wall["heard"]:
                raise SystemExit(f"notes/clues.txt night {night}: '{clue}' is not in '{wall['heard']}'")
            if clue in PLAIN:
                continue
            meant = [w.strip() for w in other.split(",")] if other else [n["route"][c - 1] for c in span]
            went = [after["go"][c - after["corner"]] if after and 0 <= c - after["corner"] < len(after["go"]) else None for c in span]
            if None in went:
                known = [w for w in went if w]
                thought, worked = (", ".join(known) + ", then stopped to ask" if known else "did not act on it yet"), "Not at first"
                if any(k != m for k, m in zip(went, meant) if k):
                    worked = "No"
            else:
                thought, worked = ", ".join(went), "Yes" if went == meant else "No"
            rows.append((night, clue, ", ".join(meant), thought, worked))
    table = ["| Night | Clue | The wall meant | The survivor took it as | Worked |", "|---:|---|---|---|---|"]
    table += [f"| {a} | {cell(b)} | {c} | {d} | {e} |" for a, b, c, d, e in rows]
    tally = {k: sum(r[4] == k for r in rows) for k in ("Yes", "Not at first", "No")}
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


def score_table(games):
    rows = ["| Player | Model | People saved | Last night | Words used | `harder` |", "|---|---|---:|---:|---:|---:|",
            "| Simple robots with a phrasebook | no AI | 6 | 9 | not measured | 0 |"]
    for g in sorted(games, key=lambda g: -g["saved"]):
        models = sorted({m for c in g["calls"] for m in c.get("models_used") or []}) or [g["model"]]
        rows.append(f"| {g['name']}{'' if g['over'] else ' (not finished)'} | {', '.join(models)} | {g['saved']} | {g['nights'][-1]['night']} | {g['used']} | {g['harder']} |")
    return "\n".join(rows)


def dark_nights(game, count=5):
    ns = game["nights"]
    picks = sorted({round(i * (len(ns) - 1) / (count - 1)) for i in range(count)})
    chosen = [ns[i] for i in picks]
    row = lambda cells: "| " + " | ".join(cell(c) for c in cells) + " |"
    return "\n".join([row([""] + [f"Night {n['night']}" for n in chosen]), "|---" * (len(chosen) + 1) + "|",
                      row(["Words gone before the call"] + [n["used"] - sum(len(s["new"]) for s in n["steps"] if s["kind"] == "wall") for n in chosen]),
                      row(["The caller"] + [f"{n['name']}, {n['job']}" for n in chosen]),
                      row(["The way home"] + [", ".join(n["route"]) for n in chosen]),
                      row(["What the wall got through"] + [" / ".join(s["heard"] for s in n["steps"] if s["kind"] == "wall") for n in chosen]),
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

Every clue for left, ahead or right that wasn't a plain direction word (left, right, ahead, straight, forward). Which words belong to which corner is my reading. The way that was right, the way the survivor took and whether it worked come from the log. "Not at first" means the survivor stopped to ask before acting on all of it.

{count} clues: {tally['Yes']} worked, {tally['Not at first']} did not work at first, {tally['No']} were taken the wrong way.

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
