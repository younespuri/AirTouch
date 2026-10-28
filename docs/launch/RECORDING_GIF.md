# How to record the demo GIF

The GIF is the single most important asset. 80% of whether people star depends on this.

## Target spec

- **Length:** 12-15 seconds
- **Size:** 720px wide, under 6 MB (GitHub README limit is 10 MB but smaller loads faster)
- **Frame rate:** 15-20 FPS (balance of smoothness vs size)
- **Format:** .gif (not .mp4 — GitHub preview won't autoplay mp4 in README)

## The script (do this in order)

Start AirTouch, position the camera, then record a single take of:

1. **0-2s:** You wave your hand into frame, HUD shows "Whiteboard mode"
2. **2-6s:** Index finger up, write the word "**hello**" in the air — big and clear
3. **6-8s:** Open your hand, erase a part of it
4. **8-9s:** Press TAB (visible in HUD) → switches to Mouse mode
5. **9-12s:** Move cursor across the screen, pinch to click something visible (open a folder, click a button)
6. **12-14s:** Pinch and hold, drag something to show drag-and-drop
7. **14-15s:** Hold frame on a clean HUD showing "AirTouch · 30 FPS"

Rehearse 2-3 times before recording. One clean take is better than 10 messy ones.

## Tools

### Option A: ScreenToGif (Windows, free, recommended)
1. Download from https://www.screentogif.com/
2. Open it, pick "Recorder"
3. Position the frame around the AirTouch window (both the camera feed and the whiteboard)
4. Record at 15 FPS
5. Stop → the built-in editor opens
6. **Edit → Reduce Frame Count** → remove duplicate frames (often cuts size by 40%)
7. **Edit → Resize** → width 720
8. File → Save As → GIF → save to `docs/demo.gif`

### Option B: OBS + ezgif.com
1. OBS Studio → Window Capture → record the AirTouch window
2. Save as .mp4
3. Go to https://ezgif.com/video-to-gif
4. Upload, set width 720, FPS 15, Save As demo.gif

### Option C: Peek (Linux)
```bash
sudo apt install peek
peek
```

## Where to put it

Save as `F:/app-pro/ai-projects/AI-Mouse/docs/demo.gif`

Then in README.md, find the line:
```html
<!-- <p align="center"><img src="docs/demo.gif" alt="AirTouch demo" width="720"></p> -->
```
Uncomment it (remove the `<!--` and `-->`).

## Also: short vertical cut for Twitter / Fireship

Create a **9:16 vertical** 30-second version too. Same content, zoomed in
on the hand + a small HUD. Save as `docs/demo_vertical.mp4`. Use this when
replying to tech influencers on Twitter.

## Common mistakes to avoid

- ❌ Dim room with low-light webcam noise — turn on a lamp
- ❌ Fast chaotic movements — slow and clean reads better in a 15s loop
- ❌ Writing something ambiguous — "hello" or your project name reads instantly
- ❌ No HUD visible — people need to see what mode it's in
- ❌ GIF over 10 MB — won't inline-render on some GitHub clients
