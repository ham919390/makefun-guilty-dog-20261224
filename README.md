# Caught Red-Pawed: The Guilty Dog Christmas

[![make.fun competition](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/ham919390/makefun-guilty-dog-20261224/rank.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/ham919390/makefun-guilty-dog-20261224/reward.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

One funny picture for the [make.fun](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
"Caught Red-Pawed: The Guilty Dog Christmas Picture Contest": a golden
retriever beside a toppled Christmas dinner and a fallen turkey, gravy
smeared on its nose, a turkey leg and a shiny red ornament in its mouth,
staring at the viewer with huge innocent eyes.

![entry](entry.png)

## How it runs

`main.py` is stdlib-only: it copies `entry.png` (720x720, under 1 MiB)
to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

`gen.py` is the local build step: it downscales the generated artwork
with Pillow to the largest square size (at most 1024x1024) whose PNG
fits the 1 MiB gate, and writes `entry.png`.
