#!/usr/bin/env python3
"""make.fun entry for news-image-20261128: sum up 28 November's world news.

Renders the front page from news.json and writes it to /output/entry.png.
Deterministic: no network, no clock, no randomness.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from render import build_front_page


def main():
    with open(os.path.join(HERE, "news.json"), "r", encoding="utf-8") as fh:
        news = json.load(fh)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    build_front_page(news, out_path)
    size = os.path.getsize(out_path)
    print(f"wrote {out_path} ({size} bytes) for {news['date']}")


if __name__ == "__main__":
    main()
