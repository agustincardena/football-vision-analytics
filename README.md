# Football Vision Analytics

Computer vision system that automatically extracts pass data from broadcast football match videos.

## Status

🚧 Work in progress — Phase 1: video processing with OpenCV.

## Planned pipeline

1. Detect players, referees and ball (YOLO)
2. Track players across frames
3. Assign players to teams by jersey color
4. Map image positions to real pitch coordinates (homography)
5. Detect possession and passes
6. Export events and generate statistics and visualizations

## Tech stack

Python · OpenCV · Ultralytics YOLO · supervision · NumPy · pandas

## Setup

Requires Python 3.10+ and an NVIDIA GPU (optional but recommended).

1. Create and activate a virtual environment:
    python -m venv .venv
    ..venv\Scripts\Activate.ps1

2. Install PyTorch (see `requirements.txt` for the command).
3. Verify the environment:
    python src/check_env.py