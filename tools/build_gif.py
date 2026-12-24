"""python tools/build_gif.py: films docs/index.html with headless Chrome or Edge into docs/replay.gif. Needs Pillow."""
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

from gamelog import ROOT, load

W, H, PER_SHEET = 960, 600, 8
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            "google-chrome", "chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def shots(game, nights):
    """(night, how far into the night, how long to hold the frame in ms)"""
    for n in nights:
        yield from ((n, k, ms) for k, ms in ((.06, 900), (.3, 1500), (.55, 900), (.66, 350), (.72, 350), (.78, 350), (.84, 350), (.995, 1300)))


def main():
    browser = next(b for b in BROWSERS if Path(b).exists() or shutil.which(b))
    game = load(ROOT / "runs" / "claude-sonnet")
    nights = [int(x) for x in sys.argv[1:]] or [n["night"] for n in game["nights"]][:: max(1, len(game["nights"]) // 6)]
    frames = list(shots(game, nights))
    page = (ROOT / "docs" / "index.html").as_uri()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        d = Path(d)

        def sheet(i):  # several moments stacked in one tall page, so the browser starts only a few times
            part = frames[i:i + PER_SHEET]
            html, png = d / f"{i}.html", d / f"{i}.png"
            html.write_text("<style>body{margin:0}iframe{display:block;border:0}</style>" + "".join(
                f'<iframe width={W} height={H} src="{page}?frame=1&night={n}&t={k}"></iframe>' for n, k, _ in part), encoding="utf-8")
            subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            f"--user-data-dir={d / f'profile{i}'}", f"--window-size={W},{H * len(part)}", "--virtual-time-budget=4000",
                            f"--screenshot={png}", html.as_uri()], capture_output=True, timeout=120, check=True)
            whole = Image.open(png).convert("RGB")
            return [whole.crop((0, H * j, W, H * (j + 1))) for j in range(len(part))]

        with ThreadPoolExecutor(3) as pool:
            images = [im for part in pool.map(sheet, range(0, len(frames), PER_SHEET)) for im in part]
    images = [im.quantize(192, dither=Image.Dither.NONE) for im in images]
    out = ROOT / "docs" / "replay.gif"
    images[0].save(out, save_all=True, append_images=images[1:], duration=[ms for *_, ms in frames], loop=0, optimize=True)
    print(f"{len(images)} frames, nights {nights}, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
