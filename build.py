#!/usr/bin/env python3
"""Build the news-image-20261203 entry.

1. Probe loop: render index-probe.html (height:auto) at 1400x1500 and
   measure the natural height. If slack < 6px, drop 2 ALSO items (one
   row) and retry. ALSO is priority-ordered, so trimming drops the
   weakest items first and never drops a region's last story.
2. Final render at 1400x1400 TWICE; sha256 must be identical.
3. Downsample to 1024 (entry.png, the submit file) + 300 (entry-300.png).
"""
import hashlib
import os
import subprocess
import sys

from PIL import Image
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.path.expanduser(
    "~/.cache/ms-playwright/chromium_headless_shell-1255/"
    "chrome-headless-shell-linux64/chrome-headless-shell")
BG = np.array([255, 255, 255])


def render(url, out, size):
    r = subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-sandbox",
         "--screenshot=" + out, "--window-size=%d,%d" % size,
         "--hide-scrollbars", url],
        capture_output=True, text=True, timeout=180)
    if not os.path.exists(out):
        raise RuntimeError("render failed: " + r.stderr[-500:])


def natural_height(png):
    """Last row containing real content (ignores the paper background)."""
    im = Image.open(png).convert("RGB")
    a = np.asarray(im).astype(int)
    diff = np.abs(a - BG).sum(axis=2)
    rows = np.where((diff > 12).sum(axis=1) >= 3)[0]
    return int(rows.max()) + 1 if len(rows) else 0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def main():
    sys.path.insert(0, HERE)
    from gen import ALSO
    also = len(ALSO)  # dynamic: was hardcoded 33, broke when ALSO shrank
    while also >= 0:
        subprocess.run([sys.executable, "gen.py", "--also", str(also),
                        "--probe", "--out", "index-probe.html"],
                       cwd=HERE, check=True, capture_output=True)
        render("file://" + os.path.join(HERE, "index-probe.html"),
               os.path.join(HERE, "probe-1400.png"), (1400, 1500))
        nat = natural_height(os.path.join(HERE, "probe-1400.png"))
        slack = 1400 - nat
        print("also=%d stories=%d natural=%d slack=%d"
              % (also, 13 + also, nat, slack), flush=True)
        if slack >= 6:
            break
        also -= 2
    if also < 0:
        raise RuntimeError("cannot fit even 0 ALSO items")
    # final render, twice, must be byte-identical
    subprocess.run([sys.executable, "gen.py", "--also", str(also),
                    "--out", "index.html"], cwd=HERE, check=True,
                   capture_output=True)
    hashes = []
    for i in (1, 2):
        out = os.path.join(HERE, "entry-1400-%d.png" % i)
        render("file://" + os.path.join(HERE, "index.html"), out,
               (1400, 1400))
        hashes.append(sha256(out))
        print("render %d sha256 %s" % (i, hashes[-1]), flush=True)
    assert hashes[0] == hashes[1], "RENDER NOT DETERMINISTIC"
    im = Image.open(os.path.join(HERE, "entry-1400-1.png")).convert("RGB")
    assert im.size == (1400, 1400), im.size
    im1024 = im.resize((1024, 1024), Image.LANCZOS)
    # RGB 1024 is 1,057,748 bytes > 1 MiB limit. Quantize to 256 colours
    # (flat newspaper palette; text stays crisp, verified by eye).
    im1024.save(os.path.join(HERE, "entry-rgb.png"), optimize=True)
    q = im1024.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                        dither=Image.Dither.NONE)
    q.save(os.path.join(HERE, "entry.png"), optimize=True)
    # 300px gate is checked on the SUBMIT file, so derive it from entry.png
    Image.open(os.path.join(HERE, "entry.png")).convert("RGB").resize(
        (300, 300), Image.LANCZOS).save(
        os.path.join(HERE, "entry-300.png"), optimize=True)
    print("entry.png sha256 %s (%d bytes)"
          % (sha256(os.path.join(HERE, "entry.png")),
             os.path.getsize(os.path.join(HERE, "entry.png"))))
    print("FINAL also=%d stories=%d slack=%d"
          % (also, 13 + also, slack))


if __name__ == "__main__":
    main()
