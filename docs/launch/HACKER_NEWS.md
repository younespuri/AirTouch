# Hacker News launch

## Posting rules (critical)

- Post Tuesday or Wednesday, 8-10am Pacific (16:00-18:00 UTC).
- One post, one try. If it flops, wait a month.
- Reply to EVERY comment in the first 2 hours. HN rewards engagement.
- Do NOT ask friends to upvote — HN detects it and shadow-bans.

## Title candidates (ranked)

Pick the one you're most comfortable defending in comments.

1. **Show HN: AirTouch – Touchless mouse and air whiteboard using your webcam** ← recommended
2. Show HN: Write on your screen with your finger, no touchscreen needed
3. Show HN: Virtual mouse and air whiteboard from a laptop webcam, 100% local
4. Show HN: A hackable gesture-controlled mouse in <2000 lines of Python

## URL
```
https://github.com/younespuri/AirTouch
```

## First comment (post 1 minute after submitting)

```
Author here. I built AirTouch after I kept wanting to annotate my slides
during a talk without picking up a stylus. It turns a standard laptop webcam
into two things one TAB apart: a virtual mouse (pinch to click, two fingers
to scroll) and an air whiteboard (one finger writes, open hand erases).

The whole pipeline is pure Python — MediaPipe HandLandmarker for 21 landmarks,
some geometry for gestures normalized by palm size (so it works at any
distance), a One Euro filter for the cursor, and PyAutoGUI for the actual
mouse. ~30 FPS on CPU, zero GPU needed. Everything runs locally; the
webcam feed never leaves your machine.

Tested on Windows 11. macOS/Linux should work — same stack — community
reports welcome. Happy to answer anything about the gesture detection or
smoothing.
```

## Comment prep (anticipated questions)

**"Why not just use the trackpad?"**
> It's for cases where you can't — mid-presentation, hands-dirty workshops,
> accessibility. Also fun. The air whiteboard is where I actually use it most.

**"Latency?"**
> ~33ms per frame on CPU, plus One Euro filter adds <1 frame of lag at normal
> speed. The filter is adaptive — stays calm when the hand is still, snappy
> when it moves fast.

**"How does it handle multiple hands?"**
> Currently uses the first detected hand. Two-hand gestures (zoom, rotate)
> are on the roadmap.

**"Comparison to [Project X]?"**
> Fair — a few gesture-mouse projects exist. AirTouch adds the whiteboard
> mode, the One Euro smoothing, and a hackable modular codebase with tests.
> Not trying to replace anything, more "what if this was clean enough to
> fork and build on."

**"Can I run on mobile/phone cam?"**
> Yes — any virtual webcam app (DroidCam, Iriun) works. Pass --camera N.

## After submission

- Pin the HN post on your Twitter.
- Reply to EVERY comment within 30 min for the first 4 hours.
- If it hits front page: expect 20-50 issues/PRs in 48 hours. Respond fast,
  even just "noted, thanks" — momentum feeds momentum.
