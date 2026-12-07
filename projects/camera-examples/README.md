# Python Camera Examples

A collection of small Python computer-vision experiments using a webcam, OpenCV, and MediaPipe.

## Examples

| Script | What it demonstrates | Run |
|---|---|---|
| `detect_eyes.py` | Eye detection with an OpenCV Haar cascade | `python detect_eyes.py` |
| `smile.py` | Face and smile detection with Haar cascades | `python smile.py` |
| `fingers.py` | Hand landmarks and counting extended fingers with MediaPipe | `python fingers.py` |
| `robot.py` | Face mesh visualization with a cyborg-style overlay | `python robot.py` |
| `replace_eyes.py` | Replaces eye regions using Face Mesh landmarks | `python replace_eyes.py` |
| `replace_face.py` | Affine mask overlay aligned to facial landmarks | `python replace_face.py` |

## Requirements

- Python 3.10–3.12 (recommended)
- A working webcam
- Windows, macOS, or Linux with a graphical desktop session

Install dependencies:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

Run one example at a time from the repository root. Press **q** in the video window to exit.

## Assets and configuration notes

- `replace_eyes.py` expects `ojo_izquierdo.png` and `ojo_derecho.png` in the working directory. Add your own image assets before running it.
- `replace_face.py` currently expects a mask image. Update `MASK_PATH` near the top of the script to the absolute path of your own transparent PNG mask.
- The repository includes `anonymous.png`, but the script's configured mask path must be changed to point to it if that is the intended asset.
- Camera index `0` means the default webcam. Change it if your device uses another index.
- Camera access and OpenCV display windows require local desktop permissions; headless servers are not suitable without additional configuration.

## Troubleshooting

- If the camera does not open, close other applications using it and try another camera index.
- If MediaPipe cannot be installed, use a supported Python version (3.10–3.12) and reinstall inside a clean virtual environment.
- On Linux, install the system packages required by OpenCV and your camera backend.

## Project scope

These are independent learning examples, not a single production application. Each script has its own input, visual behavior, and runtime requirements.

---

Maintained by [@xwcamor](https://github.com/xwcamor).
