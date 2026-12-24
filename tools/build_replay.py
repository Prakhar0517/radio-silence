"""python tools/build_replay.py [folder with games]: writes docs/index.html from the logs."""
import json
import sys
from pathlib import Path

from gamelog import ROOT, all_games, load


def build(games, out):
    keep = ("name", "model", "harder", "nights")
    # "</" is escaped so that nothing a player says can end the script tag
    data = json.dumps([{k: g[k] for k in keep} for g in games], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (ROOT / "tools" / "replay_template.html").read_text(encoding="utf-8").replace("/*DATA*/[]", data)
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        build([load(Path(sys.argv[1]))], Path(sys.argv[2]))
    else:
        games = sorted(all_games(), key=lambda g: g["name"] != "claude-sonnet")
        build(games, ROOT / "docs" / "index.html")
