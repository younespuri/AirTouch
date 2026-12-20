<h1 align="center">AirTouch · Virtual Mouse and Air Whiteboard</h1>

<p align="center">
  <b>Draw with your index finger. Pinch to click.</b><br>
  AirTouch uses Python, MediaPipe and OpenCV for real-time hand tracking. Your webcam frames stay on your computer.
</p>

<p align="center">
  <img src="docs/banner.png" alt="AirTouch webcam hand tracking for drawing and cursor control" width="100%">
</p>

<p align="center">
  <a href="https://github.com/younespuri/AirTouch/actions/workflows/ci.yml"><img src="https://github.com/younespuri/AirTouch/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.12%2B-3776AB" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/MediaPipe-hand%20tracking-FF6F00" alt="MediaPipe">
  <img src="https://img.shields.io/badge/OpenCV-real--time-5C3EE8" alt="OpenCV">
  <img src="https://img.shields.io/badge/runs-100%25%20local-00C853" alt="100% local">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow" alt="MIT License"></a>
  <img src="https://img.shields.io/github/stars/younespuri/AirTouch?style=social" alt="Stars">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp;
  <a href="#first-gestures">First gestures</a> &nbsp;·&nbsp;
  <a href="#gestures">Gestures</a> &nbsp;·&nbsp;
  <a href="#how-it-works">How it works</a> &nbsp;·&nbsp;
  <a href="#roadmap">Roadmap</a>
</p>

## Quick start

You need Python 3.12+, Git and a webcam. You can run `python main.py --help` before installing the dependencies.

```bash
git clone https://github.com/younespuri/AirTouch.git
cd AirTouch
python main.py --help
python -m venv .venv
```

Activate the environment with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell
or `source .venv/bin/activate` in Bash. Then run:

```bash
python -m pip install -r requirements.txt
python download_model.py    # one-time, ~7.8 MB hand model
python main.py
```

## First gestures

1. **Draw a circle.** AirTouch opens in whiteboard mode. Raise your index finger and trace a circle below the toolbar. Open your hand to erase it.
2. **Move the cursor.** Press `TAB` in the AirTouch window to switch to virtual mouse mode. Point at an empty area of a blank document.
3. **Click once.** Briefly pinch your thumb and index finger, then release. Keep them together while moving to drag.

Mouse mode controls your system cursor. With the AirTouch window focused, press `SPACE` to pause or `ESC` to quit.

### If startup fails

| Symptom | What to check |
| --- | --- |
| Missing module | Use the same Python interpreter for installation and launch. On Windows, try `.\.venv\Scripts\python.exe -m pip check`. |
| Missing model | Run `python download_model.py` once from the project directory. If the model is already there, check your working directory first. |
| Cannot open camera | Check OS camera permissions, close competing apps and try `python main.py --camera 1`. |
| No frames from a virtual camera | Start the feed in the camera app before launching AirTouch. |

> **Tip:** press `B` to dim the camera so your writing glows, and `SPACE` to pause at any time.

Options: `python main.py --mode mouse` starts in mouse mode, `--camera 1` picks another webcam.

## Gestures

### Air whiteboard

| Gesture / key | Action |
| --- | --- |
| Index finger up | Write |
| Open hand | Erase |
| Two fingers up | Move without drawing |
| Hover a button on the top bar | Pick color / brush size / undo / clear / save |
| `Z` / `C` / `S` | Undo / clear / save to `outputs/` |
| `B` | Dim the camera so strokes stand out |
| `N` / `[` `]` | Next color / thinner, thicker pen |

### Virtual mouse

| Gesture | Action |
| --- | --- |
| Index finger up | Move the cursor |
| Thumb + index pinch | Click (tap) or drag (hold and move) |
| Thumb + middle pinch | Right click |
| Two fingers up, move up/down | Scroll |
| Relaxed hand | Idle |

### Anywhere

| Key | Action |
| --- | --- |
| `TAB` | Switch mode |
| `SPACE` | Pause / resume |
| `Q` or `ESC` | Quit |

## How it works

1. **MediaPipe HandLandmarker** looks for 21 landmarks on each detected hand. AirTouch can downscale frames for faster detection.
2. `airtouch/hand.py` turns landmarks into gestures: which fingers are up and how close fingertips are, all normalized by palm size, so gestures stay stable as you move closer or farther.
3. Each mode in `airtouch/modes.py` maps gestures to actions. The virtual mouse maps an *active region* of the frame onto your whole screen and drives the real cursor through **PyAutoGUI**.
4. The cursor passes through a [One Euro filter](https://gery.casiez.net/1euro/) (`airtouch/smoothing.py`) that stays calm when your hand is still and responsive when it moves fast.

```
AirTouch/
├── main.py               # capture loop + mode switching
├── config.py             # every tunable parameter in one place
├── download_model.py     # fetches the hand model
├── airtouch/
│   ├── hand.py           # pure hand geometry (no camera/ML deps)
│   ├── hand_tracking.py  # MediaPipe HandLandmarker wrapper
│   ├── modes.py          # MouseMode, WhiteboardMode
│   ├── smoothing.py      # One Euro filter
│   ├── toolbar.py        # on-screen whiteboard toolbar
│   └── hud.py            # on-screen overlay
└── tests/                # pytest suite, runs in CI
```

## Tuning

Everything lives in [`config.py`](config.py):

- **Gestures too eager or too stubborn?** Adjust the matching `*_ratio` (lower = harder to trigger).
- **Handwriting shaky?** Raise `pen_smoothing` (more points averaged = smoother, slightly more lag).
- **Slow machine?** Lower `detection_width`; the display stays full resolution.
- **Cursor feel:** `min_cutoff` and `beta` tune the One Euro filter.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

[Gesture tests](tests/test_core.py) use synthetic hand positions and a fake mouse. [Startup tests](tests/test_startup.py) simulate a busy camera, a missing model and a lost video feed. Neither suite requires a webcam or a model download.

## Roadmap

- [ ] Two-hand gestures (zoom, rotate)
- [ ] Record your own custom gestures
- [ ] Shape snapping on the whiteboard (straight lines, circles)
- [ ] Export the whiteboard as a transparent PNG or a video
- [ ] Verified macOS and Linux support

Ideas, bug reports and pull requests are welcome. The roadmap is a good place to start. See [CONTRIBUTING.md](CONTRIBUTING.md) to get set up.

## FAQ

**Can I use AirTouch offline?** After installing the dependencies and downloading the hand model, you can run AirTouch offline. [Hand tracking](airtouch/hand_tracking.py) processes frames locally.

**Which platforms have been tested?** The project targets Windows 11. Reports from macOS and Linux users are welcome.

**How can I check performance?** Look at the FPS counter in the top-right corner. If tracking feels slow, try reducing `detection_width` in [config.py](config.py). Compare the results under the same lighting and camera settings.

**Can I use a phone as the camera?** If your computer recognises the phone as a webcam, start its video feed and select the camera index with `python main.py --camera 1`. The correct index varies by device.

## License

[MIT](LICENSE)

<p align="center"><sub>If AirTouch made you smile, a star helps other people find it.</sub></p>
