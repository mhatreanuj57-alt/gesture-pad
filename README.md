# GesturePad 🖐️⌨️

**Control your keyboard with hand gestures — webcam in, keypresses out.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Tasks-FF6F00?logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?logo=opencv&logoColor=white)
[![Stars](https://img.shields.io/github/stars/a18-n03/gesture-pad?style=flat&color=FFD700)](https://github.com/a18-n03/gesture-pad/stargazers)
[![Issues](https://img.shields.io/github/issues/a18-n03/gesture-pad?style=flat&color=FF6F5E)](https://github.com/a18-n03/gesture-pad/issues)

Real-time hand tracking (MediaPipe Tasks) → geometric gesture classification →
key actions with hold-to-trigger + cooldown. Works with any app or game.
When the physical macropad arrives, the output layer swaps to serial/BLE —
the CV brain stays the same.

## Gestures (default mapping)

| Gesture | Key | Edit in `gestures.json` |
|---|---|---|
| 🤏 Pinch | `Space` | any key |
| ✌️ Peace | `Enter` | any key |
| ✊ Fist | `Ctrl` | any key |
| 👍 Thumbs up | `Volume up` | any key |
| ☝️ Point | `1` | any key |
| 🖐️ Open palm | *(neutral)* | — |

## Run

```bash
pip install -r requirements.txt
python main.py
```

Press **Q** in the video window to quit. Edit `gestures.json` to remap keys
(single characters or names: `space`, `enter`, `ctrl`, `up`, `volume_up`, `play_pause`...).

## How it works

```
webcam 30fps → MediaPipe HandLandmarker (21 landmarks, VIDEO mode)
  → geometry classifier (finger-extended checks, palm-normalized pinch gap)
    → stability filter (4 identical frames) + 0.45s per-gesture cooldown
      → pynput keypress
```

- **Pinch** = thumb-tip to index-tip gap < 32% of palm width
- **Finger up** = tip farther from wrist than its PIP joint (scale-invariant)
- Priority: pinch > peace > fist/thumbs > point > open palm

## Tested

- 21 FPS on CPU (integrated graphics laptop)
- Latency gesture→keypress: <100ms after stability window

## Roadmap

- [ ] Macropad serial output (XIAO nRF52840 BLE) — swap `actions.py`
- [ ] Custom gesture recording (per-user calibration)
- [ ] Two-hand combos
- [ ] Mouse cursor mode (point = move, pinch = click)

---

<div align="center">
<sub>Built by <a href="https://github.com/a18-n03">Anuj Mhatre</a> · BTech CSE (AI & ML)</sub>
</div>
