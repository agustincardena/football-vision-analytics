"""Play a video frame by frame in a window. Press 'q' to quit."""

import sys
from pathlib import Path

import cv2

VIDEO_PATH = Path("data/sample.mp4")
DISPLAY_WIDTH = 960  # Smaller window so it fits on the laptop screen.


def main() -> None:
    capture = cv2.VideoCapture(str(VIDEO_PATH))
    if not capture.isOpened():
        print(f"Could not open video: {VIDEO_PATH}")
        sys.exit(1)

    fps = capture.get(cv2.CAP_PROP_FPS)
    delay_ms = int(1000 / fps)  # Time between frames to play at normal speed.

    frames_read = 0
    while True:
        success, frame = capture.read()
        if not success:
            break  # No more frames: the video ended.

        frames_read += 1
        if frames_read == 1:
            print(f"Frame shape (height, width, channels): {frame.shape}")

        # Resize only for display. The original frame is not modified.
        scale = DISPLAY_WIDTH / frame.shape[1]
        small = cv2.resize(frame, None, fx=scale, fy=scale)

        cv2.imshow("Video", small)

        # Wait delay_ms for a key press. If it is 'q', stop playing.
        if cv2.waitKey(delay_ms) & 0xFF == ord("q"):
            break

    print(f"Frames read: {frames_read}")
    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()