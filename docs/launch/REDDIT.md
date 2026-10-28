# Reddit launch

Different sub, different angle. Never copy-paste the same post across subs — Reddit penalizes it.

Stagger: one sub per day over a week. Watch what sticks.

## r/Python

**Title:** `AirTouch — I turned my laptop webcam into a touchless mouse and air whiteboard (pure Python)`

**Body:**
```
Hey r/Python,

Spent a few weekends on this and wanted to share. AirTouch uses MediaPipe
HandLandmarker + OpenCV + PyAutoGUI to turn a plain webcam into:

- a virtual mouse (pinch to click, two fingers to scroll)
- an air whiteboard (index finger to write, open hand to erase)

One TAB between them. Everything is local, ~30 FPS on CPU, no GPU needed.

Code is modular (each gesture is a small class), has a pytest suite that
runs in CI, and every tunable parameter is in a single config.py. Should
be easy to fork and add your own gestures.

Repo: https://github.com/younespuri/AirTouch

Would love feedback on the gesture detection (it's all geometry normalized
by palm size, which turned out to be the trick for distance-invariance).
```

## r/SideProject

**Title:** `My side project: touchless mouse + air whiteboard from any webcam`

**Body:**
```
Launched this today. It's been a weekend project that kept growing.

Problem I wanted to solve: I give talks and keep wishing I could annotate
slides mid-sentence without picking up a stylus. AirTouch turns a standard
webcam into exactly that — plus a virtual mouse mode for general use.

What it does:
- One finger up = write / move cursor
- Thumb + index pinch = click
- Open hand = erase
- Two fingers = scroll or hover
- TAB = switch between whiteboard and mouse

Stack: Python + MediaPipe + OpenCV + PyAutoGUI. Runs ~30 FPS on CPU, 100%
local. Windows tested, mac/linux should work.

https://github.com/younespuri/AirTouch

Feedback and bug reports welcome. The next step is two-hand gestures.
```

## r/opencv

**Title:** `Modular hand-gesture virtual mouse built on MediaPipe HandLandmarker`

**Body:**
```
Sharing a project that might interest this sub. Uses MediaPipe
HandLandmarker (Tasks API, video mode) for the 21 landmarks, then a
small geometry module turns them into gestures normalized by palm size
so recognition stays stable as the hand moves closer or farther.

Smoothing is a One Euro filter (not a Kalman — much simpler, and feels
better for cursor control because it adapts cutoff frequency to hand
speed).

Code: https://github.com/younespuri/AirTouch

Open to critique on the detection pipeline — happy to discuss the tradeoffs
between MediaPipe Tasks vs the older Solutions API, and why I went with
Tasks even though the docs are thinner.
```

## r/programming (ONLY if HN did well)

**Title:** `Show: AirTouch — a 2000-line Python gesture-controlled mouse`

**Body:** short, link + 2 sentences, let the title do the work.

## Timing

- Monday 9am ET → r/SideProject (friendly audience)
- Tuesday HN launch
- Wednesday → r/Python (if HN went well, link it)
- Thursday → r/opencv
- Friday → r/programming (only if there's momentum)

Watch the first 30 min of each post — if it has 0 upvotes after 15 min,
the post is dead, don't fight it.
