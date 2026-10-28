First tagged release of AirTouch.

## What's in it

- **Virtual mouse mode** — pinch to click, two fingers to scroll, pinch-and-hold to drag
- **Air whiteboard mode** — index finger to write, open hand to erase, hover-driven toolbar
- **One Euro filter** smoothing for the cursor (adaptive — calm when still, snappy when fast)
- **Palm-size normalization** so gestures stay stable at any distance from the camera
- **100% local** — no cloud, no account, no telemetry, your webcam feed never leaves your machine
- **Pure Python** on MediaPipe HandLandmarker + OpenCV + PyAutoGUI (~30 FPS on CPU)
- Unit-tested, CI-covered, every tunable in a single `config.py`

## Quick start

```bash
git clone https://github.com/younespuri/AirTouch.git
cd AirTouch
pip install -r requirements.txt
python download_model.py
python main.py
```

Raise one finger and write. Open your hand to erase. Press `TAB` for mouse mode.

## Tested on

Windows 11 with a standard laptop webcam. macOS / Linux reports welcome — same stack, should work.

## What's next

See the [roadmap](https://github.com/younespuri/AirTouch#roadmap). Two-hand gestures and custom gesture recording are the next big items. Issues and PRs welcome.
