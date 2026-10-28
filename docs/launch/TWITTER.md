# Twitter / X thread

Attach the GIF demo to tweet 1. That's non-negotiable — the GIF is 80% of what gets a retweet.

Post Tuesday around the HN launch time. Pin the thread for a week.

---

**Tweet 1** (hook + GIF)
```
I turned my laptop webcam into a touchless mouse and an air whiteboard.

No special camera. No cloud. ~30 FPS on CPU. 100% local.

Open source → github.com/younespuri/AirTouch

🧵
```
[attach docs/demo.gif]

**Tweet 2** (how it works, quick)
```
The pipeline:

MediaPipe gets 21 hand landmarks from the webcam feed.
Pure Python geometry turns them into gestures, all normalized by palm
size so recognition stays stable as you move closer or farther.

No training, no GPU, no cloud call.
```

**Tweet 3** (the smoothing trick)
```
Cursor jitter is the hardest problem.

I tried Kalman, exponential averaging, moving window. All felt either
sluggish or shaky.

The fix: a One Euro filter. It gets calmer when your hand is still and
snappier when it moves fast. Felt right in 10 minutes.
```

**Tweet 4** (the whiteboard mode)
```
TAB switches to the air whiteboard.

Index finger up → write
Two fingers → move without drawing
Open hand → erase

Hover a button in the top bar to pick color, undo, save. No clicks needed —
clicks are what we don't have.
```

**Tweet 5** (private + local)
```
What AirTouch does NOT do:

❌ Send your webcam anywhere
❌ Phone home
❌ Require an account
❌ Need a GPU
❌ Need a special camera

The whole repo is a single `git clone` + `pip install` away. ~2000 lines
of Python. Audit it in an evening.
```

**Tweet 6** (who it's for)
```
Built this because I kept wanting to annotate slides mid-talk without
picking up a stylus.

Useful for:
- Presenters
- Teachers / streamers overlaying drawings on camera
- Accessibility (anyone finding a mouse painful)
- CV students — the pipeline is small and tested
```

**Tweet 7** (invite contribution)
```
Roadmap, open to PRs:

→ Two-hand gestures (zoom, rotate)
→ Record your own custom gestures
→ Shape snapping on the whiteboard
→ Export whiteboard as transparent PNG
→ macOS/Linux verification

If any of these calls to you, I'd love a hand.
```

**Tweet 8** (soft CTA)
```
If AirTouch made you smile, a ⭐ on GitHub helps other people find it:
github.com/younespuri/AirTouch

And I'd love to see what you build with it — tag me when you do.
```

---

## Who to tag/reply-to on launch day

Reply to recent tweets from these accounts with a short "built this with X,
thought you'd like it" + GIF. Don't just @-mention them in your thread —
nobody looks at notifications.

- @hardmaru — ML researcher, loves fun CV demos
- @karpathy — if the demo is impressive
- @Fireship_dev — if you make a 30-sec vertical cut, might pick it up
- @svpino — ML/CV content, often shares projects
- @ThePrimeagen — if the code is clean

**Don't spam.** One reply per account, with substance.
