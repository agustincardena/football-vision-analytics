"""Open a video file and print its basic properties."""

import sys
from pathlib import Path

import cv2

VIDEO_PATH = Path("data/sample.mp4")


def main() -> None:
    if not VIDEO_PATH.exists():
        print(f"Video not found: {VIDEO_PATH}")
        sys.exit(1)

    capture = cv2.VideoCapture(str(VIDEO_PATH))

    if not capture.isOpened():
        print(f"Could not open video: {VIDEO_PATH}")
        sys.exit(1)

    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = capture.get(cv2.CAP_PROP_FPS)
    frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = frame_count / fps if fps > 0 else 0

    print(f"File: {VIDEO_PATH}")
    print(f"Resolution: {width}x{height}")
    print(f"FPS: {fps:.2f}")
    print(f"Total frames: {frame_count}")
    print(f"Duration: {duration:.1f} seconds")

    # Release the file so other programs can use it.
    capture.release()


if __name__ == "__main__":
    main()