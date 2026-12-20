<h1 align="center">AirTouch</h1>

<p align="center">
  <b>Turn any webcam into a touchless mouse and air whiteboard.</b><br>
  Write in the air with your finger. Click without touching anything. Runs locally with a webcam.
</p>

<p align="center">
  <img src="docs/banner.png" alt="AirTouch — touch your computer without touching it" width="100%">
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
  <a href="#demo">Demo</a> &nbsp;·&nbsp;
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp;
  <a href="#gestures">Gestures</a> &nbsp;·&nbsp;
  <a href="#how-it-works">How it works</a> &nbsp;·&nbsp;
  <a href="#roadmap">Roadmap</a>
</p>

## Demo

<!-- Record ~12s of air-writing + cursor control, save as docs/demo.gif, uncomment next line -->
<!-- <p align="center"><img src="docs/demo.gif" alt="AirTouch demo" width="720"></p> -->

> Point your finger at the screen and start writing. Pinch to click. Open your hand to erase.
> Everything runs on your laptop's CPU at ~30 FPS. No cloud, no account, no special camera.

## Why AirTouch?

- **📝 Two tools, one hand** &mdash; a virtual mouse and an air whiteboard, one `TAB` apart.
- **🔒 100% local, 100% private** &mdash; no cloud, no telemetry, your webcam feed never leaves your machine.
- **🎥 No special hardware** &mdash; the laptop webcam you already own is enough.
- **✨ Feels smooth** &mdash; a [One Euro filter](https://gery.casiez.net/1euro/) removes hand tremor without adding lag.
- **📏 Works at any distance** &mdash; every gesture is measured relative to your hand size.
- **🧱 Built to last** &mdash; modular, unit-tested, CI-covered. Adding a new mode is one small class.

## Quick start

Use Python 3.12+ and run the commands from the project directory. On Windows,
you can inspect the controls before installing any packages.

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
python download_model.py    # one-time, ~7.5 MB hand model
python main.py
```

AirTouch starts in **whiteboard mode**. Raise one index finger to draw.
To test your first click, open a blank document, press `TAB` in AirTouch,
point at the document and briefly pinch your thumb and index finger together,
then release. Holding the pinch starts a drag. Press `SPACE` in AirTouch to pause.

### If startup fails

| Symptom | What to check |
| --- | --- |
| Missing module | Use the same Python interpreter for installation and launch. On Windows, try `.\.venv\Scripts\python.exe -m pip check`. |
| Missing model | Run `python download_model.py` once from the project directory. If the model is already there, check your working directory first. |
| Cannot open camera | Check OS camera permissions, close competing apps and try `python main.py --camera 1`. |
| No frames from a virtual camera | Start the feed in the camera app before launching AirTouch. |

> **Tip:** press `B` to dim the camera so your writing glows, and `SPACE` to pause at any time.

Options: `python main.py --mode mouse` starts in mouse mode, `--camera 1` picks another webcam.
Tested on Windows 11 with a standard laptop webcam.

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

1. **MediaPipe HandLandmarker** (Tasks API, video mode) finds 21 hand landmarks in every frame, on a downscaled copy for speed.
2. `airtouch/hand.py` turns landmarks into gestures: which fingers are up and how close fingertips are, all normalized by palm size, so gestures stay stable as you move closer or farther.
3. Each mode in `airtouch/modes.py` maps gestures to actions. The virtual mouse maps an *active region* of the frame onto your whole screen and drives the real cursor through **PyAutoGUI**.
4. The cursor passes through a **One Euro filter** (`airtouch/smoothing.py`) that stays calm when your hand is still and responsive when it moves fast.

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

Covers the smoothing filter, hand geometry, the toolbar, whiteboard write / erase / undo, and every
mouse gesture (against a fake mouse). No webcam or model download needed.

## Roadmap

- [ ] Two-hand gestures (zoom, rotate)
- [ ] Record your own custom gestures
- [ ] Shape snapping on the whiteboard (straight lines, circles)
- [ ] Export the whiteboard as a transparent PNG or a video
- [ ] Verified macOS and Linux support

Ideas, bug reports and pull requests are welcome; the roadmap is a good place to start. See [CONTRIBUTING.md](CONTRIBUTING.md) to get set up.

## Who is this for?

- **Presenters** who want to annotate a slide mid-sentence without picking up a stylus.
- **Teachers and streamers** drawing on top of their camera feed.
- **Accessibility** &mdash; anyone who finds a trackpad or mouse painful to use.
- **Builders and hackers** who want a clean, hackable base for gesture-driven interfaces.
- **Students of computer vision** &mdash; the whole pipeline is <2000 lines of Python with tests.

## FAQ

**Does it work without an internet connection?** Yes. Everything &mdash; model, inference, cursor control &mdash; runs locally.

**Is my webcam feed sent anywhere?** No. There is no network call at runtime. Audit the code; it's small.

**Which operating systems are supported?** Windows 11 is tested and verified. macOS and Linux should work (same stack), community reports welcome.

**How fast is it?** ~30 FPS on a mid-range laptop CPU. No GPU required.

**Can I use my phone camera?** Yes, with any virtual-webcam app (DroidCam, EpocCam, Iriun). Pass `--camera <index>`.

## License

[MIT](LICENSE)

<p align="center"><sub>If AirTouch made you smile, a star helps other people find it.</sub></p>
