import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import cv2

from src.actions import load_config
from src.gestures import classify
from src.hands import detect_frame

load_config()
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("ERROR: no webcam")
    sys.exit(1)

print("camera open - capturing 60 frames, show your hand!")
counts = {}
t0 = time.time()
for i in range(60):
    ok, frame = cap.read()
    if not ok:
        continue
    lms = detect_frame(frame, i * 33)
    if lms:
        g = classify(lms[0])
        counts[g] = counts.get(g, 0) + 1
cap.release()
print(f"done in {time.time() - t0:.1f}s")
print("detected:", counts or "no hand seen")
