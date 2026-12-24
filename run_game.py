"""run_game.py: plays Radio Silence with Claude. The rules live in radio_silence.py.

    python run_game.py --model sonnet --name claude-sonnet     the real game, saved in runs/claude-sonnet/
    python run_game.py --model sonnet --trial easy             3 easy nights, saved in trials/
    python run_game.py --model sonnet --trial hard --seed 100 --harder 0
    python run_game.py --model sonnet --test-calls             one call to each player, nothing is played

Run the same command again to carry on a stopped game from the same step.
Exit codes: 0 finished, 2 a call failed twice, 3 usage limit, 4 call limit reached, 5 not signed in.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from radio_silence import (SURVIVOR_SCHEMA, TRIAL_BURNED, TRIAL_NIGHT, WALL_SCHEMA, Game,
                           survivor_briefing, wall_briefing)

HERE = Path(__file__).resolve().parent
CALL_TIMEOUT = 600  # seconds
EXIT = {"failed": 2, "usage limit": 3, "call limit": 4, "not signed in": 5}


class Stop(Exception):
    def __init__(self, why, detail=""):
        super().__init__(f"{why}: {detail}")
        self.why = why


def now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def clean(text):
    """Take folder paths, the user name, session IDs, emails and keys out of an error message."""
    text = re.sub(r"[A-Za-z]:[\\/][^\s\"']+|/(?:home|Users)/[^\s\"']+", "<path>", str(text))
    text = re.sub(r"[0-9a-f]{8}-[0-9a-f-]{27}", "<id>", text)
    text = re.sub(r"\b(?:sk-|session_|req_|msg_)[\w-]+", "<id>", text)
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<email>", text)
    user = os.environ.get("USERNAME") or os.environ.get("USER")
    return (text.replace(user, "<user>") if user else text)[:600]


def ask_claude(model, schema, briefing_file, report):
    """One claude -p call. Returns (answer or None, facts for the log). Only listed fields are kept."""
    exe = shutil.which("claude")
    if not exe:
        raise Stop("failed", "the claude command was not found")
    args = [exe, "-p", "--safe-mode", "--tools", "", "--model", model, "--output-format", "json",
            "--json-schema", json.dumps(schema), "--system-prompt-file", str(briefing_file), "--no-session-persistence"]
    started, clock = now(), time.monotonic()
    facts = {"started": started, "model_asked_for": model}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as empty:  # players start in an empty folder
        try:
            done = subprocess.run(args, input=report, capture_output=True, text=True, encoding="utf-8",
                                  errors="replace", cwd=empty, timeout=CALL_TIMEOUT)
        except subprocess.TimeoutExpired:
            return None, {**facts, "measured_ms": round((time.monotonic() - clock) * 1000), "error": "timed out"}
    facts["measured_ms"] = round((time.monotonic() - clock) * 1000)
    try:
        out = json.loads(done.stdout)
    except json.JSONDecodeError:
        return None, {**facts, "error": clean(done.stderr or done.stdout or f"exit code {done.returncode}")}
    facts.update(models_used=sorted(out.get("modelUsage") or {}), duration_ms=out.get("duration_ms"),
                 usage=out.get("usage"), estimated_cost_usd_at_api_prices=out.get("total_cost_usd"))
    answer = out.get("structured_output")
    if out.get("is_error") or not isinstance(answer, dict) or any(k not in answer for k in schema["required"]):
        return None, {**facts, "error": clean(out.get("result") or out.get("errors") or out.get("subtype") or "no structured_output")}
    return answer, facts


def why_failed(error):
    text = error.lower()
    if re.search(r"not logged in|/login|authenticat|invalid api key|oauth", text):
        return "not signed in"
    if re.search(r"usage limit|hit your .*limit|limit reached|limit.*resets", text):
        return "usage limit"
    return "failed"


class Runner:
    """Keeps state.json (to carry on) and log.jsonl (the record) in one folder."""

    def __init__(self, folder, model, new_game, max_calls):
        self.folder, self.model, self.max_calls = folder, model, max_calls
        self.log_file, self.state_file = folder / "log.jsonl", folder / "state.json"
        (folder / "briefings").mkdir(parents=True, exist_ok=True)
        if self.state_file.exists():
            state = json.loads(self.state_file.read_text(encoding="utf-8"))
            if state["model"] != model:
                sys.exit(f"{folder.name} was started with --model {state['model']}. Use another --name for {model}.")
            self.game, self.calls = Game.load(state["game"]), state["calls"]
            self.lines, self.events_logged = state["log_lines"], state["events_logged"]
            # If the program died between writing the log and the state, drop the half-recorded step.
            lines = self.log_file.read_text(encoding="utf-8").splitlines(keepends=True)
            if len(lines) > self.lines:
                self.log_file.write_text("".join(lines[:self.lines]), encoding="utf-8", newline="\n")
            if not self.game.over:
                self.write("resumed", calls=self.calls)
        else:
            self.game, self.calls, self.lines, self.events_logged = new_game(), 0, 0, 0
            self.log_file.write_text("", encoding="utf-8")
            self.write("game_created", model=model, seed=self.game.seed, harder=self.game.harder, first_night=self.game.night)
        self.save()

    def write(self, kind, **details):
        with self.log_file.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"time": now(), "type": kind, **details}, ensure_ascii=False) + "\n")
        self.lines += 1

    def save(self):
        for event in self.game.events[self.events_logged:]:
            self.write("event", **event)
        self.events_logged = len(self.game.events)
        state = {"model": self.model, "calls": self.calls, "log_lines": self.lines,
                 "events_logged": self.events_logged, "game": self.game.save()}
        temp = self.state_file.with_suffix(".tmp")
        temp.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
        os.replace(temp, self.state_file)

    def briefing(self):
        wall = self.game.turn == "wall"
        file = self.folder / "briefings" / ("wall.txt" if wall else f"night-{self.game.night:02d}-survivor.txt")
        text = wall_briefing() if wall else survivor_briefing(self.game.person())
        file.write_text(text, encoding="utf-8", newline="\n")
        return file

    def ask(self):
        game, who = self.game, self.game.turn
        report = game.wall_report() if who == "wall" else game.survivor_report()
        schema = WALL_SCHEMA if who == "wall" else SURVIVOR_SCHEMA
        for attempt in (1, 2):
            if self.max_calls and self.calls >= self.max_calls:
                raise Stop("call limit", f"{self.calls} Claude calls made")
            answer, facts = ask_claude(self.model, schema, self.briefing(), report)
            self.calls += 1
            self.write("call", night=game.night, who=who, name=None if who == "wall" else game.person()[0],
                       attempt=attempt, report=report, answer=answer, **facts)
            self.save()
            if answer is not None:
                return answer
            why = why_failed(facts["error"])
            if why != "failed" or attempt == 2:
                raise Stop(why, facts["error"])
            time.sleep(5)

    def play(self, last_night=None):
        game = self.game
        while not game.over and not (last_night and game.night > last_night):
            before = len(game.events)
            try:
                answer = self.ask()
            except Stop as stop:
                self.write("stopped", why=stop.why)
                self.save()
                raise
            game.wall_says(answer) if game.turn == "wall" else game.survivor_does(answer)
            self.save()
            for e in game.events[before:]:
                show(e)
        print(f"\nSaved {len(game.saved)}, lost {len(game.lost)}, {self.calls} Claude calls. {game.over or 'Trial finished.'}", flush=True)


def show(e):
    line = {"wall_speaks": lambda: f"wall: {e['heard']}",
            "survivor_acts": lambda: f"{e['name']}: {e['said']}  -> {', '.join(e['go']) or 'stays'} (needed {', '.join(e['needed'])})",
            "saved": lambda: f"SAVED {e['name']}", "bitten": lambda: f"BITTEN {e['name']}: {e['how']}"}.get(e["event"])
    if line:
        print(f"night {e['night']:2d} | {line()}", flush=True)


def test_calls(model):
    """One call to each player, to see that the needed fields come back."""
    game, folder = Game(seed=99), HERE / "trials" / "test-calls"
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "log.jsonl").open("a", encoding="utf-8", newline="\n") as log:
        for who in ("wall", "survivor"):
            wall = who == "wall"
            file = folder / f"{who}.txt"
            file.write_text(wall_briefing() if wall else survivor_briefing(game.person()), encoding="utf-8", newline="\n")
            report = game.wall_report() if wall else game.survivor_report()
            answer, facts = ask_claude(model, WALL_SCHEMA if wall else SURVIVOR_SCHEMA, file, report)
            line = {"time": now(), "type": "call", "who": who, "report": report, "answer": answer, **facts}
            log.write(json.dumps(line, ensure_ascii=False) + "\n")
            print(json.dumps({k: v for k, v in line.items() if k != "report"}, ensure_ascii=False, indent=1), flush=True)
            if answer is None:
                raise Stop(why_failed(facts["error"]), facts["error"])
            if wall:
                game.wall_says(answer)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Play Radio Silence with Claude.")
    p.add_argument("--model", default="sonnet")
    p.add_argument("--name", help="folder name in runs/ (default: claude-<model>)")
    p.add_argument("--trial", choices=("easy", "hard"))
    p.add_argument("--seed", type=int, help="hard trials only")
    p.add_argument("--harder", type=int, help="hard trials only; the real game reads settings.json")
    p.add_argument("--max-calls", type=int, default=400, help="stop and ask after this many calls (0 = no limit)")
    p.add_argument("--test-calls", action="store_true")
    a = p.parse_args()
    if not a.trial and (a.seed is not None or a.harder is not None):
        p.error("--seed and --harder are for hard trials. The real game is always seed 1 with settings.json.")
    name = a.name or f"claude-{a.model}"
    if not re.fullmatch(r"[\w.-]+", name) or not name.strip("."):
        p.error("--name may hold only letters, digits, dots, dashes and underscores")
    try:
        if a.test_calls:
            test_calls(a.model)
        elif a.trial == "easy":
            Runner(HERE / "trials" / f"{name}-easy-99", a.model, lambda: Game(seed=99), a.max_calls).play(3)
        elif a.trial == "hard":
            seed, harder = 100 if a.seed is None else a.seed, a.harder or 0
            Runner(HERE / "trials" / f"{name}-hard-{seed}", a.model,
                   lambda: Game(seed, harder, TRIAL_BURNED, TRIAL_NIGHT), a.max_calls).play(TRIAL_NIGHT + 3)
        else:
            settings = json.loads((HERE / "settings.json").read_text(encoding="utf-8"))
            Runner(HERE / "runs" / name, a.model, lambda: Game(seed=1, harder=settings["harder"]), a.max_calls).play()
    except Stop as stop:
        print(f"\nStopped, {stop}\nThe game is saved. Run the same command again to carry on.", flush=True)
        sys.exit(EXIT[stop.why])


if __name__ == "__main__":
    main()
