# Python Voice and Face Background Example

A real-time experiment that combines webcam face tracking, a face-mask overlay, and microphone audio pitch processing.

## Features
- Webcam capture with OpenCV
- Face landmarks using MediaPipe Face Mesh
- Affine alignment of a transparent face-mask image
- Microphone input and speaker output using PyAudio
- Pitch adjustment configured in semitones

## Requirements
- Python 3.10–3.12 (recommended)
- Webcam, microphone, and audio output device
- Desktop session with camera and microphone permissions
- Transparent PNG mask image

## Installation
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

PyAudio depends on PortAudio. On some systems, especially Windows, installation may require a compatible prebuilt wheel or PortAudio development libraries. Consult the PyAudio installation instructions if pip cannot build it.

## Configure and run
Set `MASK_PATH` in `example.py` to the path of your transparent PNG mask. The current value (`C:/image.png`) is only an example.

```bash
python example.py
```

Press **q** in the video window to exit.

## Notes
- The audio processing loop runs in a background thread. Stop the application normally so audio streams can be closed.
- The pitch-shifting routine is an educational experiment, not a high-quality audio time-stretching implementation.
- Do not process other people's camera or microphone feeds without their knowledge and consent.
- This is a local demonstration, not a production-ready voice changer.

---
Maintained by [@xwcamor](https://github.com/xwcamor).
