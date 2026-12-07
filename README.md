# Python AI Projects

A single repository for practical Python experiments and small applications involving computer vision, speech, automation, and AI.

## Projects

| Project | Description | Folder |
|---|---|---|
| Camera Examples | Webcam experiments with OpenCV and MediaPipe: eye/smile detection, hand landmarks, face mesh, and visual overlays. | [projects/camera-examples](projects/camera-examples/) |
| Voice and Face | Real-time webcam face-mask overlay with microphone audio pitch processing. | [projects/voice-face](projects/voice-face/) |
| Text to Voice | Flask application for user registration, login, and text-to-speech generation with gTTS and MySQL. | [projects/text-to-voice](projects/text-to-voice/) |
| Notifier | Notification project source archive and deployment guide. | [projects/notifier](projects/notifier/) |

## Repository layout

```text
Python-AI/
├── README.md
└── projects/
    ├── camera-examples/
    ├── voice-face/
    ├── text-to-voice/
    └── notifier/
```

## Setup

Projects are independent. **Do not install every dependency into one shared environment.** Create a separate virtual environment in the project folder you intend to run, then follow that project's README and install its own `requirements.txt`.

Example:

```bash
cd projects/camera-examples
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS / Linux
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Some projects require hardware (webcam, microphone, speakers), a local MySQL database, or external image assets. Read the project-specific instructions before running them.

## Scope

This repository is a curated collection of independent learning projects, not a unified Python package or production platform. Each project keeps its own dependencies and runtime configuration.

## Maintainer

[@xwcamor](https://github.com/xwcamor)
