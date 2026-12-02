"""Draw on every frame of a video and save the result as a new video."""

import sys
from pathlib import Path

import cv2

from draw_on_video import draw_overlay

INPUT_PATH = Path("data/sample.mp4")
OUTPUT_PATH = Path("outputs/sample_drawn.mp4")


def main() -> None:
    capture = cv2.VideoCapture(str(INPUT_PATH))
    if not capture.isOpened():
        print(f"Could not open video: {INPUT_PATH}")
        sys.exit(1)

    fps = capture.get(cv2.CAP_PROP_FPS)
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))

    # Create the output folder if it does not exist yet.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    fourcc = cv2.VideoWriter.fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(OUTPUT_PATH), fourcc, fps, (width, height))
    if not writer.isOpened():
        print(f"Could not create video: {OUTPUT_PATH}")
        sys.exit(1)

    frame_index = 0
    while True:
        success, frame = capture.read()
        if not success:
            break

        draw_overlay(frame, frame_index, total_frames, fps)
        writer.write(frame)

        frame_index += 1
        if frame_index % 50 == 0:
            print(f"Processed {frame_index}/{total_frames} frames")

    capture.release()
    writer.release()
    print(f"Done. {frame_index} frames saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()