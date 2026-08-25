"""GesturePad - control your keyboard with hand gestures via webcam."""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import cv2

from src.actions import load_config, trigger
from src.gestures import GESTURE_ORDER, classify
from src.hands import detect_frame

COOLDOWN = 0.45
SMOOTH_N = 4


def main():
    config = load_config()
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERROR: webcam not found")
        sys.exit(1)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 960)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 540)

    print("GesturePad running - press Q in the video window to quit")
    print("mapping:")
    for g in GESTURE_ORDER:
        print(f"  {g:10s} -> {config.get(g) or '-'}")
    print()

    history, last_fired = [], {}
    frame_id, t0, frames = 0, time.time(), 0

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frames += 1
        frame_id += 1

        landmarks_list = detect_frame(frame, frame_id * 33)
        gesture = "none"
        if landmarks_list:
            lm = landmarks_list[0]
            gesture = classify(lm)
            history.append(gesture)
            history = history[-SMOOTH_N:]

            stable = len(history) == SMOOTH_N and len(set(history)) == 1 and history[-1] != "unknown"
            now = time.time()
            if stable and (now - last_fired.get(history[-1], 0)) > COOLDOWN:
                action = trigger(history[-1])
                if action:
                    last_fired[history[-1]] = now
                    gesture = f"{history[-1]} > {action}"
        else:
            history.clear()

        for lm in landmarks_list:
            for x, y, _ in lm:
                px, py = int(x * frame.shape[1]), int(y * frame.shape[0])
                cv2.circle(frame, (px, py), 4, (0, 255, 120), -1)

        fps = frames / max(time.time() - t0, 1e-6)
        color = (0, 200, 255) if ">" in gesture else (255, 255, 255)
        cv2.putText(frame, gesture.upper(), (12, 34),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2)
        cv2.putText(frame, f"FPS {fps:.0f}", (12, frame.shape[0] - 14),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (180, 180, 180), 1)
        cv2.imshow("GesturePad", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
