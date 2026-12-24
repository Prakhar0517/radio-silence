"""Reads runs/<name>/log.jsonl into plain numbers and nights. Everything published comes from here."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(folder):
    lines = [json.loads(x) for x in (folder / "log.jsonl").read_text(encoding="utf-8").splitlines()]
    made = next(x for x in lines if x["type"] == "game_created")
    game = {"name": folder.name, "model": made["model"], "seed": made["seed"], "harder": made["harder"], "over": None,
            "nights": [], "started": lines[0]["time"], "ended": lines[-1]["time"], "calls": [x for x in lines if x["type"] == "call"]}
    for e in (x for x in lines if x["type"] == "event"):
        kind = e["event"]
        if kind == "night_starts":
            night = {k: e[k] for k in ("night", "name", "age", "job", "opening", "route", "points")}
            night.update(steps=[], saved=False, bitten=False, how="", used=e["words_used_so_far"])
            game["nights"].append(night)
        elif kind == "wall_speaks":
            night["used"] = e["words_used_so_far"]
            night["steps"].append({"kind": "wall", "plan": e["plan"], "said": e["said"], "heard": e["heard"], "new": e["new_words"],
                                   "repeated": e["repeated_words"], "not": e["not_words"], "notebook": e["notebook"], "used": e["words_used_so_far"]})
        elif kind == "survivor_acts":
            night["steps"].append({"kind": "survivor", **{k: e[k] for k in ("understood", "said", "go", "corner", "needed")}})
        elif kind == "saved":
            night["saved"] = True
        elif kind == "bitten":
            night.update(bitten=True, how=e["how"])
        elif kind == "game_over":
            game["over"] = e["why"]
    game["nights"] = [n for n in game["nights"] if n["steps"]]
    game["saved"] = sum(n["saved"] for n in game["nights"])
    game["lost"] = sum(n["bitten"] for n in game["nights"])
    game["used"] = game["nights"][-1]["used"] if game["nights"] else 0
    return game


def all_games():
    return [load(p.parent) for p in sorted((ROOT / "runs").glob("*/log.jsonl"))]


def total(game, *keys):
    """Adds up one measured field over all calls. None if it was never measured."""
    found = []
    for c in game["calls"]:
        for k in keys:
            c = (c or {}).get(k)
        if isinstance(c, (int, float)):
            found.append(c)
    return sum(found) if found else None
