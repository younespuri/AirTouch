"""AirTouch: gesture-controlled virtual mouse and air whiteboard.

Run:
    python main.py                    # start in whiteboard mode
    python main.py --mode mouse       # start in virtual-mouse mode
    python main.py --camera 1         # use a different webcam

Keys:
    TAB    switch mode
    SPACE  pause / resume control
    Q/ESC  quit
    Whiteboard: C clear | S save | [ ] thickness | N color
"""
import argparse
import time

from contextlib import ExitStack
from pathlib import Path

from config import Config


def parse_args():
    p = argparse.ArgumentParser(description="AirTouch gesture control")
    p.add_argument("--camera", type=int, default=None, help="camera index")
    p.add_argument("--width", type=int, default=None, help="capture width")
    p.add_argument("--height", type=int, default=None, help="capture height")
    p.add_argument("--mode", choices=["mouse", "whiteboard"], default="whiteboard",
                   help="mode to start in (default: whiteboard)")
    return p.parse_args()


def main():
    args = parse_args()
    cfg = Config()
    if args.camera is not None:
        cfg.camera_index = args.camera
    if args.width:
        cfg.frame_width = args.width
    if args.height:
        cfg.frame_height = args.height

    try:
        import cv2
        from airtouch.hand_tracking import HandTracker
        from airtouch.modes import MouseMode, WhiteboardMode
    except ModuleNotFoundError as exc:
        raise SystemExit(
            f"[ERROR] Missing module {exc.name!r}. In this environment, run: "
            "python -m pip install -r requirements.txt"
        ) from None

    if not Path(cfg.model_path).is_file():
        raise SystemExit(
            f"[ERROR] Missing {cfg.model_path}. From the AirTouch directory, "
            "run: python download_model.py"
        )

    with ExitStack() as cleanup:
        cam = cv2.VideoCapture(cfg.camera_index)
        cleanup.callback(cam.release)
        if not cam.isOpened():
            raise SystemExit(
                f"[ERROR] Cannot open camera {cfg.camera_index}. Check camera permissions, "
                "close other camera apps and try a different index with --camera."
            )
        cam.set(cv2.CAP_PROP_FRAME_WIDTH, cfg.frame_width)
        cam.set(cv2.CAP_PROP_FRAME_HEIGHT, cfg.frame_height)

        tracker = HandTracker(cfg)
        cleanup.callback(tracker.close)
        modes = [MouseMode(cfg), WhiteboardMode(cfg)]
        for mode in modes:
            cleanup.callback(mode.reset)
        run_loop(cfg, args.mode, cam, tracker, modes)
    print("AirTouch stopped")


def run_loop(cfg, start_mode, cam, tracker, modes):
    import cv2
    from airtouch.hud import render as render_hud

    idx = 0 if start_mode == "mouse" else 1
    window = "AirTouch"
    cv2.namedWindow(window, cv2.WINDOW_NORMAL)
    try:
        cv2.resizeWindow(window, cfg.frame_width, cfg.frame_height)
        paused = False
        prev_t = time.monotonic()
        fps = 0.0
        print("AirTouch running.  TAB=switch  SPACE=pause  Q=quit")
        while True:
            ok, frame = cam.read()
            if not ok:
                raise SystemExit(
                    f"[ERROR] Camera {cfg.camera_index} stopped delivering frames. "
                    "Reconnect the camera or restart the virtual camera feed."
                )
            if cfg.flip_horizontal:
                frame = cv2.flip(frame, 1)

            hand = tracker.process(frame)
            if hand is not None:
                tracker.draw(frame, hand)

            mode = modes[idx]
            output = mode.process(frame, hand, paused)

            now = time.monotonic()
            dt = now - prev_t
            prev_t = now
            if dt > 0:
                fps = 0.9 * fps + 0.1 * (1.0 / dt)  # smoothed FPS

            other_name = modes[(idx + 1) % len(modes)].name
            render_hud(output, mode, fps, paused, other_name, hand)
            cv2.imshow(window, output)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):  # Q or ESC
                break
            if key == 9:  # TAB
                mode.reset()
                idx = (idx + 1) % len(modes)
            elif key == 32:  # SPACE
                paused = not paused
                if paused:
                    mode.reset()
            elif key != 255:
                mode.handle_key(key)
    finally:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
