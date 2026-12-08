# Twisting Petal Wheel

A twisting petal wheel coded in pure Python. Rounded corners and a slow rotation build a fiery spiral.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **twisting_petal_wheel.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("twisting_petal_wheel", every=2)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Each round draws four rounded corners joined by straight lines, then the turtle turns a little. Repeat it 120 times and the squares twist into a petal wheel.

## Follow
Instagram: @codingwithvishesh
