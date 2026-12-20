"""Startup regression tests. No camera, desktop or model required."""
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import cv2
import pytest

import main


def test_help_without_site_packages():
    result = subprocess.run(
        [sys.executable, "-S", str(Path(main.__file__).resolve()), "--help"],
        capture_output=True, text=True, check=True,
    )
    assert "default: whiteboard" in result.stdout


@pytest.fixture
def setup_camera(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["main.py", "--camera", "1"])
    camera = Mock()
    monkeypatch.setattr(cv2, "VideoCapture", camera)
    tracker = Mock()
    monkeypatch.setitem(sys.modules, "airtouch.hand_tracking", SimpleNamespace(HandTracker=tracker))
    return camera, tracker


def test_missing_model_before_camera(setup_camera):
    camera, _ = setup_camera
    with pytest.raises(SystemExit, match="download_model.py"):
        main.main()
    camera.assert_not_called()


def test_camera_busy(setup_camera):
    camera, tracker = setup_camera
    Path(main.Config().model_path).touch()
    camera.return_value.isOpened.return_value = False
    with pytest.raises(SystemExit, match="Cannot open camera 1"):
        main.main()
    camera.assert_called_once_with(1)
    camera.return_value.release.assert_called_once()
    tracker.assert_not_called()


def test_tracker_failure_releases_camera(setup_camera):
    camera, tracker = setup_camera
    Path(main.Config().model_path).touch()
    tracker.side_effect = RuntimeError("broken model")
    with pytest.raises(RuntimeError, match="broken model"):
        main.main()
    camera.return_value.release.assert_called_once()


def test_lost_feed_resets_modes_and_closes_resources(setup_camera, monkeypatch):
    from airtouch import modes

    camera, tracker = setup_camera
    Path(main.Config().model_path).touch()
    camera.return_value.read.return_value = (False, None)
    mouse, board = Mock(), Mock()
    monkeypatch.setattr(modes, "MouseMode", mouse)
    monkeypatch.setattr(modes, "WhiteboardMode", board)
    for method in ("namedWindow", "resizeWindow", "destroyAllWindows"):
        monkeypatch.setattr(cv2, method, Mock())
    with pytest.raises(SystemExit, match="Camera 1 stopped delivering frames"):
        main.main()
    mouse.return_value.reset.assert_called_once()
    board.return_value.reset.assert_called_once()
    tracker.return_value.close.assert_called_once()
    camera.return_value.release.assert_called_once()
    cv2.destroyAllWindows.assert_called_once()
