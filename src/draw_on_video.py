"""Draw text and shapes on every frame of a video. Press 'q' to quit."""

import sys
from pathlib import Path

import cv2
import numpy as np

VIDEO_PATH = Path("data/sample.mp4")
DISPLAY_WIDTH = 960

# Colors in BGR order (blue, green, red).
GREEN = (0, 255, 0)
RED = (0, 0, 255)
WHITE = (255, 255, 255)
YELLOW = (0, 255, 255)

FONT = cv2.FONT_HERSHEY_SIMPLEX


def draw_overlay(
    frame: np.ndarray, frame_index: int, total_frames: int, fps: float
) -> None:
    """Draw text and shapes directly on the frame (modifies it in place)."""
    height, width = frame.shape[:2]

    # Text with frame number and time. (x, y) is the bottom-left of the text.
    seconds = frame_index / fps
    label = f"Frame {frame_index} | {seconds:.2f} s"
    cv2.putText(frame, label, (30, 60), FONT, 1.5, WHITE, 3, cv2.LINE_AA)

    # Fixed rectangle in the center, like a detection box.
    top_left = (width // 2 - 150, height // 2 - 250)
    bottom_right = (width // 2 + 150, height // 2 + 250)
    cv2.rectangle(frame, top_left, bottom_right, GREEN, 4)
    cv2.putText(
        frame, "player", (top_left[0], top_left[1] - 15), FONT, 1.2, GREEN, 3, cv2.LINE_AA
    )

    # Filled circle that moves from left to right during the video.
    progress = frame_index / total_frames  # Goes from 0.0 to 1.0.
    circle_center = (int(width * progress), height - 150)
    cv2.circle(frame, circle_center, 30, RED, -1)

    # Line from the bottom of the box to the circle.
    box_bottom = (width // 2, height // 2 + 250)
    cv2.line(frame, box_bottom, circle_center, YELLOW, 3)


def main() -> None:
    capture = cv2.VideoCapture(str(VIDEO_PATH))
    if not capture.isOpened():
        print(f"Could not open video: {VIDEO_PATH}")
        sys.exit(1)

    fps = capture.get(cv2.CAP_PROP_FPS)
    total_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    delay_ms = int(1000 / fps)

    frame_index = 0
    while True:
        success, frame = capture.read()
        if not success:
            break

        draw_overlay(frame, frame_index, total_frames, fps)

        scale = DISPLAY_WIDTH / frame.shape[1]
        small = cv2.resize(frame, None, fx=scale, fy=scale)
        cv2.imshow("Video", small)

        if cv2.waitKey(delay_ms) & 0xFF == ord("q"):
            break

        frame_index += 1

    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()